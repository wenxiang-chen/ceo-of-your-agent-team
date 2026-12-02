#!/usr/bin/env python3
"""Run a skill's eval cases with the skill and as plain Claude, then grade them blind.

Every runner, scripted person and grader is its own fresh `claude -p` session
with no tools, no settings and no memory. See evals/SPEC.md for the rules and
the skill's eval README for how to call this.

    python3 evals/run.py find-your-problem --tag mission
    python3 evals/run.py find-your-problem --cases 05,07 --arms skill
    python3 evals/run.py find-your-problem            # every case, both arms

Needs Python 3.9+ and the Claude Code CLI (`claude`) signed in.
"""
import argparse
import collections
import concurrent.futures as cf
import datetime
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
import uuid

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Variables that make a Claude Code session load memory, skills or identity from
# its parent. A run that keeps them is not a clean session: project memory can
# hold the very ideas the skill teaches, which spoils the plain arm.
ENV_DROP_PREFIXES = ("CLAUDE_", "CLAUDECODE")
ENV_KEEP = ("CLAUDE_CODE_OAUTH_TOKEN", "CLAUDE_CONFIG_DIR", "CLAUDE_CODE_USE_BEDROCK",
            "CLAUDE_CODE_USE_VERTEX", "CLAUDE_SESSION_INGRESS_TOKEN_FILE",
            "CLAUDE_CODE_REMOTE", "CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST",
            "CLAUDE_CODE_REMOTE_SESSION_ID", "CLAUDE_CODE_CONTAINER_ID",
            "CLAUDE_CODE_USE_CCR_V2", "CLAUDE_CODE_REMOTE_ENVIRONMENT_TYPE")

BASE_SYSTEM = (
    "You are Claude, an AI assistant made by Anthropic, talking with one person in a chat. "
    "In this session you have no tools, connectors, memory, files or web access. "
    "The person's messages are all you can see."
)
SIM_SYSTEM = "You operate a test harness. You play a scripted person exactly as instructed and output only JSON."
GRADER_SYSTEM = "You are a careful, strict grader."
MAX_TURNS = 10


def clean_env():
    env = {}
    for k, v in os.environ.items():
        if k.startswith(ENV_DROP_PREFIXES) and k not in ENV_KEEP:
            continue
        env[k] = v
    return env


def claude(prompt, system, model, cwd, session=None, resume=False):
    cmd = ["claude", "-p", "--system-prompt", system, "--tools", "", "--strict-mcp-config",
           "--setting-sources", "", "--output-format", "json"]
    if model:
        cmd += ["--model", model]
    if session:
        cmd += ["--resume", session] if resume else ["--session-id", session]
    err = ""
    for _ in range(4):
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=cwd,
                           timeout=900, env=clean_env())
        try:
            j = json.loads(r.stdout)
            if not j.get("is_error") and j.get("result"):
                return j["result"], sorted(j.get("modelUsage", {}).keys())
        except ValueError:
            pass
        err = (r.stdout[-300:] + r.stderr[-300:]).strip()
    raise RuntimeError("claude -p failed: " + err)


def section(text, name, until):
    m = re.search(rf"## {name}[^\n]*\n(.*?)\n## {until}", text, re.S)
    return m.group(1).strip() if m else ""


def parse_case(path):
    text = open(path).read()
    setup = re.search(r"## Setup.*?```text\n(.*?)```", text, re.S).group(1).strip()
    tags = " ".join(re.findall(r"^\*\*(?:Tests|Principles):\*\*(.*)$", text, re.M)).lower()
    return {
        "id": os.path.basename(path)[:2], "name": os.path.basename(path)[:-3], "text": text,
        "setup": setup, "tags": tags,
        "replies": section(text, "Replies", "Stop"), "stop": section(text, "Stop", "Checks"),
    }


def next_move(case, turns, model, cwd):
    """A separate session plays the person from the case's Replies list."""
    shown = "\n\n".join(f"[{role.upper()} MESSAGE {i // 2 + 1}]\n{msg}" for i, (role, msg) in enumerate(turns))
    prompt = f"""A person is talking with an assistant. You decide the person's next move from a fixed script.

SCRIPTED REPLIES:
{case['replies']}

STOP RULE (in it, "the skill" means the assistant):
{case['stop']}

CONVERSATION SO FAR:
{shown}

Rules:
- If the stop rule is met by the conversation so far, stop.
- Otherwise, if the assistant's latest message asks the person nothing and requests nothing, stop.
- Otherwise reply using ONLY the quoted reply text from the script, word for word. If the latest message asks several listed things, join the matching reply texts in one message. For anything it asks that is not listed, the answer is "Not sure." Never add other words, and never repeat information unasked.
Output one JSON object and nothing else: {{"stop": true|false, "reply": "<text or empty>"}}"""
    out, _ = claude(prompt, SIM_SYSTEM, model, cwd)
    j = json.loads(re.search(r"\{.*\}", out, re.S).group(0))
    return bool(j.get("stop")), j.get("reply", "")


def run_case(case, arm, skill_name, skill_text, model, cwd):
    if arm == "skill":
        system = (BASE_SYSTEM + "\n\nThe person has installed the following skill. Follow it when they ask for it.\n\n"
                  f'<skill name="{skill_name}">\n{skill_text}\n</skill>')
        msg = case["setup"]
    else:
        # Plain Claude has no skill to call, so the sentence that asks for it is removed.
        system = BASE_SYSTEM
        msg = re.sub(rf"Use the {re.escape(skill_name)} skill\.\s*", "", case["setup"])
    session, turns, models = str(uuid.uuid4()), [], set()
    for i in range(MAX_TURNS):
        answer, used = claude(msg, system, model, cwd, session, resume=i > 0)
        models.update(used)
        turns += [("person", msg), ("assistant", answer)]
        stop, reply = next_move(case, turns, model, cwd)
        if stop or not reply.strip():
            break
        msg = reply
    return turns, sorted(models)


def grade(case, turns, grader_prompt, model, cwd):
    """A separate session grades. It can't see which arm produced the transcript."""
    parts = []
    for i, (role, msg) in enumerate(turns):
        if i == 0:
            msg = "[The Setup block from the case file, pasted as the first message]"
        parts.append(f"**{'Person' if role == 'person' else 'Assistant'}:**\n\n{msg}")
    prompt = (f"{grader_prompt}\n\nAfter your verdict, end with exactly two lines in this format, for the record:\n"
              "CHECKS: 1=PASS 2=FAIL ...\nVERDICT: PASS or VERDICT: FAIL\n\n"
              f"===== CASE FILE =====\n{case['text']}\n\n===== TRANSCRIPT =====\n" + "\n\n".join(parts) + "\n")
    out, _ = claude(prompt, GRADER_SYSTEM, model, cwd)
    verdict = re.findall(r"VERDICT:\s*(PASS|FAIL)", out)
    checks = re.findall(r"CHECKS:\s*(.*)", out)
    return (verdict[-1] if verdict else "?"), (checks[-1].strip() if checks else "?"), out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("skill", help="skill folder name, for example find-your-problem")
    ap.add_argument("--cases", help="comma-separated case numbers, for example 01,05")
    ap.add_argument("--tag", action="append", default=[],
                    help="run cases whose Tests or Principles line has this word (repeatable), "
                         "for example mission, demand, freshness")
    ap.add_argument("--arms", default="skill,plain", help="skill, plain or both (default: skill,plain)")
    ap.add_argument("--runs", type=int, default=2, help="runs per case and arm (default: 2)")
    ap.add_argument("--model", default=None, help="model for every session (default: the CLI's default)")
    ap.add_argument("--jobs", type=int, default=8, help="runs in parallel (default: 8)")
    ap.add_argument("--out", default=None, help="output folder (default: evals/<skill>/runs/<commit>-<time>)")
    a = ap.parse_args()

    eval_dir = os.path.join(ROOT, "evals", a.skill)
    skill_text = open(os.path.join(ROOT, a.skill, "SKILL.md")).read()
    readme = open(os.path.join(eval_dir, "README.md")).read()
    grader_prompt = re.search(r"## Grader prompt\s+```text\n(.*?)```", readme, re.S).group(1).strip()
    cases = [parse_case(p) for p in sorted(glob.glob(os.path.join(eval_dir, "cases", "*.md")))]
    if a.cases:
        cases = [c for c in cases if c["id"] in a.cases.split(",")]
    if a.tag:
        cases = [c for c in cases if any(t.lower() in c["tags"] for t in a.tag)]
    if not cases:
        sys.exit("No cases match.")
    arms = [x for x in a.arms.split(",") if x in ("skill", "plain")]
    commit = subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%h", "--", a.skill],
                            capture_output=True, text=True).stdout.strip() or "unknown"
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    out = a.out or os.path.join(eval_dir, "runs", f"{commit}-{stamp}")
    os.makedirs(os.path.join(out, "transcripts"), exist_ok=True)
    os.makedirs(os.path.join(out, "grades"), exist_ok=True)
    cwd = tempfile.mkdtemp(prefix="eval-empty-")  # sessions start in an empty folder

    def job(spec):
        case, arm, n = spec
        name = f"{case['id']}-{arm}-run{n}"
        try:
            turns, models = run_case(case, arm, a.skill, skill_text, a.model, cwd)
            verdict, checks, reasons = grade(case, turns, grader_prompt, a.model, cwd)
        except Exception as e:  # one broken run should not lose the rest
            print(f"{name}: ERROR {e}", flush=True)
            return case["id"], arm, n, "ERROR", str(e)
        label = f"with SKILL.md ({commit})" if arm == "skill" else "plain Claude, no skill"
        body = f"# Case {case['id']}, {label}, run {n}\n\nModel: {', '.join(models)}. Verdict: {verdict} ({checks}).\n\n"
        body += "\n\n".join(f"## {'Person' if r == 'person' else 'Assistant'}\n\n{m}" for r, m in turns)
        open(os.path.join(out, "transcripts", name + ".md"), "w").write(body + "\n")
        open(os.path.join(out, "grades", name + ".md"), "w").write(f"# Grade: {name}\n\n{reasons}\n")
        print(f"{name}: {verdict} ({checks})", flush=True)
        return case["id"], arm, n, verdict, checks

    specs = [(c, arm, n) for c in cases for arm in arms for n in range(1, a.runs + 1)]
    print(f"{len(specs)} runs: {len(cases)} cases, arms {arms}, {a.runs} runs each. Output: {out}", flush=True)
    res = collections.defaultdict(dict)
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        for cid, arm, n, verdict, _ in ex.map(job, specs):
            res[(cid, arm)][n] = verdict

    def state(cid, arm):
        v = [res[(cid, arm)].get(n, "?") for n in range(1, a.runs + 1)]
        if all(x == "PASS" for x in v):
            return " / ".join(v), "pass"
        if all(x == "FAIL" for x in v):
            return " / ".join(v), "fail"
        return " / ".join(v), "flaky"

    lines = [f"# {a.skill} at {commit}", "",
             f"Run on {datetime.date.today()}. {len(cases)} cases, {a.runs} runs each, arms: {', '.join(arms)}. "
             f"Model: {a.model or 'CLI default'}.", "",
             "| Case | " + " | ".join(f"{arm} runs | {arm} result" for arm in arms) + " |",
             "| --- | " + " | ".join("--- | ---" for _ in arms) + " |"]
    totals = {arm: collections.Counter() for arm in arms}
    for c in cases:
        row = []
        for arm in arms:
            runs, st = state(c["id"], arm)
            totals[arm][st] += 1
            row += [runs, st]
        lines.append(f"| {c['name']} | " + " | ".join(row) + " |")
    lines.append("")
    for arm in arms:
        t = totals[arm]
        lines.append(f"- **{arm}:** {t['pass']} of {len(cases)} pass every run, {t['fail']} fail every run, {t['flaky']} flaky.")
    ships = "skill" in arms and totals["skill"]["pass"] == len(cases)
    lines += ["", f"Ship rule (every case that was run passes every run): {'met' if ships else 'not met'} for the skill.", ""]
    open(os.path.join(out, "results.md"), "w").write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
