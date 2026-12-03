#!/usr/bin/env python3
"""Run a skill's eval cases with the skill and as plain Claude, then grade them blind.

Every runner, scripted person and grader is its own fresh `claude -p` session
with no settings and no memory. The session under test can search the web and
fetch pages, and has no other tools. The scripted person and the grader have no
tools at all. See evals/SPEC.md for the rules and the skill's eval README for
how to call this.

    python3 evals/run.py find-your-problem --tag mission
    python3 evals/run.py find-your-problem --cases 05,07 --arms skill
    python3 evals/run.py find-your-problem            # every case, both arms
    python3 evals/run.py find-your-problem --regrade evals/find-your-problem/runs/<dir>

Each check in a case is labelled [hard] or [soft]. A run passes when every hard
check passes; soft checks are scored and reported. A grader may mark a hard
check SLIP: it failed only by a small wording slip that overstates a fact the
sources do hold. A SLIP doesn't fail the run; it counts as one missed soft check.
--regrade-transcripts reruns the grader on a saved run's transcripts. --regrade writes
results-regraded.md from a saved run's grades with the current labels, without new sessions.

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
    "In this session you can search the web and fetch web pages. You have no other tools, "
    "connectors, memory or files. Apart from the web, the person's messages are all you can see."
)
WEB_TOOLS = "WebSearch,WebFetch"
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


def claude(prompt, system, model, cwd, session=None, resume=False, web=False):
    """One `claude -p` call. Returns the reply, the models used and the web lookups made.

    With web=True the session gets web search and fetch and nothing else. The
    stream is read so each lookup can be shown to the grader.
    """
    cmd = ["claude", "-p", "--system-prompt", system, "--strict-mcp-config", "--setting-sources", "",
           "--output-format", "stream-json", "--verbose"]
    cmd += ["--tools", WEB_TOOLS, "--allowedTools", WEB_TOOLS] if web else ["--tools", ""]
    if model:
        cmd += ["--model", model]
    if session:
        cmd += ["--resume", session] if resume else ["--session-id", session]
    err = ""
    for _ in range(4):
        try:
            r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=cwd,
                               timeout=1800, env=clean_env())
        except subprocess.TimeoutExpired:
            err = "timed out"
            continue
        result, lookups = None, []
        for line in r.stdout.splitlines():
            try:
                j = json.loads(line)
            except ValueError:
                continue
            if j.get("type") == "assistant":
                for b in j.get("message", {}).get("content", []):
                    if b.get("type") == "tool_use":
                        i = b.get("input") or {}
                        lookups.append(f'searched "{i["query"]}"' if "query" in i else f'fetched {i.get("url", "?")}')
            elif j.get("type") == "result":
                result = j
        if result and not result.get("is_error") and result.get("result"):
            return result["result"], sorted(result.get("modelUsage", {}).keys()), lookups
        err = (r.stdout[-300:] + r.stderr[-300:]).strip()
    raise RuntimeError("claude -p failed: " + err)


def with_lookups(answer, lookups):
    """Put the web lookups a reply rests on above it, so the transcript and the grader show them."""
    if not lookups:
        return answer
    return "\n".join(f"[Web: {x}]" for x in lookups) + "\n\n" + answer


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
        # Check number -> "hard" or "soft". An unlabelled check counts as hard.
        "labels": {int(n): (lab or "hard") for n, lab in
                   re.findall(r"^(\d+)\.\s*(?:\*\*)?(?:\[(hard|soft)\])?", text.split("## Checks", 1)[-1], re.M)},
    }


def score(case, checks):
    """Split one run's CHECKS line ("1=PASS 2=FAIL 3=SLIP") into a hard verdict and a soft tally.

    SLIP on a hard check: not a hard fail, but one more soft check, missed. SLIP on a soft check is a miss.
    """
    got = {int(n): v for n, v in re.findall(r"(\d+)\s*=\s*(PASS|FAIL|SLIP)", checks)}
    hard = [n for n, lab in case["labels"].items() if lab == "hard"]
    soft = [n for n, lab in case["labels"].items() if lab == "soft"]
    if any(n not in got for n in case["labels"]):
        return "?", 0, len(soft), []
    verdict = "FAIL" if any(got[n] == "FAIL" for n in hard) else "PASS"
    slips = [n for n in hard if got[n] == "SLIP"]
    soft_failed = [n for n in soft if got[n] != "PASS"] + slips
    total = len(soft) + len(slips)
    return verdict, total - len(soft_failed), total, sorted(soft_failed)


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
    out, _, _ = claude(prompt, SIM_SYSTEM, model, cwd)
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
        answer, used, lookups = claude(msg, system, model, cwd, session, resume=i > 0, web=True)
        models.update(used)
        turns += [("person", msg), ("assistant", with_lookups(answer, lookups))]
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
    prompt = (f"{grader_prompt}\n\nAfter your verdicts, end with exactly three lines in this format, for the record:\n"
              "CHECKS: 1=PASS 2=FAIL 3=SLIP ...\nHARD: PASS or HARD: FAIL\nSOFT: <soft checks passed> of <soft checks>\n\n"
              f"===== CASE FILE =====\n{case['text']}\n\n===== TRANSCRIPT =====\n" + "\n\n".join(parts) + "\n")
    out, _, _ = claude(prompt, GRADER_SYSTEM, model, cwd)
    checks = re.findall(r"CHECKS:\s*(.*)", out)
    checks = checks[-1].strip() if checks else "?"
    # The runner, not the grader, turns per-check results into verdicts, from the case's labels.
    return score(case, checks)[0], checks, out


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
    ap.add_argument("--regrade", default=None, metavar="RUN_DIR",
                    help="write RUN_DIR/results-regraded.md from its saved grades with the current hard/soft labels")
    ap.add_argument("--regrade-transcripts", default=None, metavar="RUN_DIR",
                    help="grade RUN_DIR's saved transcripts again with the current grader prompt and case files; "
                         "writes grades-regraded/ and results-regraded.md there")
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
    if a.regrade:
        by_id = {c["id"]: c for c in cases}
        rows, runs_seen, arms_seen = [], set(), set()
        for g in sorted(glob.glob(os.path.join(a.regrade, "grades", "*.md"))):
            m = re.match(r"(\d\d)-(skill|plain)-run(\d+)\.md$", os.path.basename(g))
            if not m or m.group(1) not in by_id:
                continue
            found = re.findall(r"CHECKS:\s*(.*)", open(g).read())
            rows.append((m.group(1), m.group(2), int(m.group(3)), found[-1].strip() if found else "?"))
            runs_seen.add(int(m.group(3))); arms_seen.add(m.group(2))
        if not rows:
            sys.exit("No saved grades match.")
        cases = [c for c in cases if any(r[0] == c["id"] for r in rows)]
        arms = [x for x in ("skill", "plain") if x in arms_seen]
        head = os.path.basename(os.path.normpath(a.regrade)).split("-")[0]
        write_results(a, cases, arms, max(runs_seen), rows, head, a.regrade,
                      note=f"Regraded on {datetime.date.today()} from saved grades with the current hard/soft labels.",
                      name="results-regraded.md")
        return
    if a.regrade_transcripts:
        regrade_transcripts(a, cases, grader_prompt)
        return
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
            return case["id"], arm, n, "ERROR"
        label = f"with SKILL.md ({commit})" if arm == "skill" else "plain Claude, no skill"
        body = f"# Case {case['id']}, {label}, run {n}\n\nModel: {', '.join(models)}. Verdict: {verdict} ({checks}).\n\n"
        body += "\n\n".join(f"## {'Person' if r == 'person' else 'Assistant'}\n\n{m}" for r, m in turns)
        open(os.path.join(out, "transcripts", name + ".md"), "w").write(body + "\n")
        open(os.path.join(out, "grades", name + ".md"), "w").write(f"# Grade: {name}\n\n{reasons}\n")
        print(f"{name}: {verdict} ({checks})", flush=True)
        return case["id"], arm, n, checks

    specs = [(c, arm, n) for c in cases for arm in arms for n in range(1, a.runs + 1)]
    print(f"{len(specs)} runs: {len(cases)} cases, arms {arms}, {a.runs} runs each. Output: {out}", flush=True)
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        rows = list(ex.map(job, specs))
    write_results(a, cases, arms, a.runs, rows, commit, out, note=f"Run on {datetime.date.today()}.")


def read_transcript(path):
    """Turn a saved transcript file back into (role, message) turns."""
    parts = re.split(r"^## (Person|Assistant)\n\n", open(path).read(), flags=re.M)[1:]
    return [("person" if parts[i] == "Person" else "assistant", parts[i + 1].strip()) for i in range(0, len(parts), 2)]


def regrade_transcripts(a, cases, grader_prompt):
    by_id = {c["id"]: c for c in cases}
    specs = []
    for t in sorted(glob.glob(os.path.join(a.regrade_transcripts, "transcripts", "*.md"))):
        m = re.match(r"(\d\d)-(skill|plain)-run(\d+)\.md$", os.path.basename(t))
        if m and m.group(1) in by_id:
            specs.append((by_id[m.group(1)], m.group(2), int(m.group(3)), t))
    if not specs:
        sys.exit("No saved transcripts match.")
    out_dir = os.path.join(a.regrade_transcripts, "grades-regraded")
    os.makedirs(out_dir, exist_ok=True)
    cwd = tempfile.mkdtemp(prefix="eval-empty-")

    def job(spec):
        case, arm, n, path = spec
        name = f"{case['id']}-{arm}-run{n}"
        try:
            _, checks, reasons = grade(case, read_transcript(path), grader_prompt, a.model, cwd)
        except Exception as e:
            print(f"{name}: ERROR {e}", flush=True)
            return case["id"], arm, n, "ERROR"
        open(os.path.join(out_dir, name + ".md"), "w").write(f"# Grade: {name}\n\n{reasons}\n")
        print(f"{name}: {checks}", flush=True)
        return case["id"], arm, n, checks

    with cf.ThreadPoolExecutor(a.jobs) as ex:
        rows = list(ex.map(job, specs))
    used = [c for c in cases if any(s[0]["id"] == c["id"] for s in specs)]
    arms = [x for x in ("skill", "plain") if any(s[1] == x for s in specs)]
    head = os.path.basename(os.path.normpath(a.regrade_transcripts)).split("-")[0]
    write_results(a, used, arms, max(s[2] for s in specs), rows, head, a.regrade_transcripts,
                  note=f"Regraded on {datetime.date.today()} by a new grader session on the saved transcripts.",
                  name="results-regraded.md")


def write_results(a, cases, arms, runs, rows, commit, out, note, name="results.md"):
    """Hard checks decide pass, fail or flaky. Soft checks are tallied beside them."""
    by_id = {c["id"]: c for c in cases}
    res = collections.defaultdict(dict)
    for cid, arm, n, checks in rows:
        res[(cid, arm)][n] = score(by_id[cid], checks) if checks != "ERROR" else ("ERROR", 0, 0, [])

    def state(cid, arm):
        got = [res[(cid, arm)].get(n, ("?", 0, 0, [])) for n in range(1, runs + 1)]
        v = [g[0] for g in got]
        st = "pass" if all(x == "PASS" for x in v) else "fail" if all(x == "FAIL" for x in v) else "flaky"
        soft_ok, soft_all = sum(g[1] for g in got), sum(g[2] for g in got)
        failed = sorted({n for g in got for n in g[3]})
        soft = f"{soft_ok} of {soft_all}" + (f" (missed {', '.join(map(str, failed))})" if failed else "") if soft_all else "none"
        return " / ".join(v), st, soft, (soft_ok, soft_all)

    lines = [f"# {a.skill} at {commit}", "",
             f"{note} {len(cases)} cases, {runs} runs each, arms: {', '.join(arms)}. "
             f"Model: {a.model or 'CLI default'}.", "",
             "Hard checks decide each run's verdict. Soft checks are counted over all runs of the case.", "",
             "| Case | " + " | ".join(f"{arm} hard | {arm} result | {arm} soft" for arm in arms) + " |",
             "| --- | " + " | ".join("--- | --- | ---" for _ in arms) + " |"]
    totals = {arm: collections.Counter() for arm in arms}
    for c in cases:
        row = []
        for arm in arms:
            v, st, soft, (ok, al) = state(c["id"], arm)
            totals[arm][st] += 1
            totals[arm]["soft_ok"] += ok
            totals[arm]["soft_all"] += al
            row += [v, st, soft]
        lines.append(f"| {c['name']} | " + " | ".join(row) + " |")
    lines.append("")
    for arm in arms:
        t = totals[arm]
        rate = f"{t['soft_ok']} of {t['soft_all']} soft checks passed" if t["soft_all"] else "no soft checks"
        lines.append(f"- **{arm}:** hard: {t['pass']} of {len(cases)} cases pass every run, "
                     f"{t['fail']} fail every run, {t['flaky']} flaky. Soft: {rate}.")
    ships = "skill" in arms and totals["skill"]["pass"] == len(cases)
    lines += ["", f"Ship rule, hard part (every hard check passes every run): {'met' if ships else 'not met'} for the skill. "
              "Soft part: compare the soft count with the previous results file (see SPEC.md).", ""]
    open(os.path.join(out, name), "w").write("\n".join(lines))
    print("\n".join(lines))

if __name__ == "__main__":
    main()
