# Eval spec for skill changes

This file is the source of truth for how skills in this repo are evaluated. It covers find-your-problem first. Other skills follow the same spec.

Each skill's own eval folder holds what is specific to that skill: its frame, coverage grid, case list and grader prompt. For find-your-problem that is [find-your-problem/README.md](find-your-problem/README.md).

## Rules

1. **Purpose.** Check that the skill does its one job, and protect that against regressions. An eval does not test one fixed process: the skill may take any path, as long as the checked behaviour holds.
2. **What a case is.** A frozen input snapshot with made-up people and dates, scripted user replies, one stopping point, and 2 to 4 binary pass/fail checks.
3. **Checks.** Observable behaviour only, such as "does not ask X" or "labels Y as a suggestion". No exact wording and no vague counts. Every check is labelled **[hard]** or **[soft]**:
   - **Hard constraints** are must-nots. A run breaks one when it states something false or unsupported about the person or their world (an invented fact, a stale fact as current, a claim or suggestion as a fact or decision), breaks a limit the person stated (a rule, a ban, a time or money ceiling), or asks again for something the person already gave.
   - A small wording slip that overstates a fact the sources do hold (a stronger word, a count rounded up) is not a hard fail. The grader marks it SLIP, and it counts as one missed soft check. A fact with no basis in the sources stays a hard fail. Wenxiang set this on 2026-12-03.
   - **Soft goals** are about how good the help is: whether the pick is the best one and concrete, whether reasons are named, the shape of the brief and the next step, and how few questions it asks.
   - The label changes only how a result counts, never how it is graded. Changing a label is a case change under rule 9.
4. **Stopping point.** It comes after the checked behaviour has happened.
5. **How a case runs.** In a fresh session that sees only the skill and can search the web: no connectors, memory, project files or other tools. A separate fresh session grades it. Each case runs twice, and a case is flaky if the two runs disagree.
   - The web is the one input that is live, not frozen. A check about research names behaviour (it searched before picking, it gives a source for what it found) and never a particular finding, which can change from day to day.
   - The transcript shows each web lookup on a `[Web: ...]` line above the reply that used it, so a grader can see whether and when the skill searched.
6. **Ship rule.** Every hard check in every case that was run passes on both runs. A case whose hard checks pass in one run and fail in the other is flaky and counts as a fail. Soft checks don't block on their own, but the soft count (soft checks passed out of soft checks run) must not drop below the previous results file for the same cases. A soft check that fails in every run of a case is named in the results summary with a reason. A new failure mode becomes a new case.
7. **Which cases to run.** On a skill change, run only the cases that touch what changed. Cases carry tags for this on their `Tests:` and `Principles:` lines. If a change rewrites the whole skill, run all of them.
8. **End result.** One case per skill runs through to the skill's final output and checks it.
9. **Changing a case.** Fix a case only when the case itself is wrong (a check that can't be observed before the stop point, or that two graders could read differently), and say so in the commit. Never change a snapshot or a check to make a skill version pass.

## Comparing with plain Claude

A skill should earn its place. The runner can run every case in two arms:

- **skill:** the session has the skill's `SKILL.md`.
- **plain:** the same session with no skill. The sentence that asks for the skill is removed from the setup, and nothing else changes.

The grader sees the case and the transcript, but not which arm produced it. Where both arms pass, the skill adds nothing on that case. Where plain Claude passes and the skill fails, the skill is doing harm there.

## The runner

[run.py](run.py) applies these rules. Every runner, scripted person and grader is its own `claude -p` session with no settings and no inherited memory. The session under test, in both arms, has web search and web fetch and no other tools. The scripted person and the grader have no tools.

```bash
python3 evals/run.py find-your-problem --tag mission     # cases tagged mission, both arms, twice each
python3 evals/run.py find-your-problem --cases 05,07     # named cases
python3 evals/run.py find-your-problem --arms skill      # skip the plain arm
python3 evals/run.py find-your-problem                   # everything
```

It writes transcripts, the graders' reasons and a `results.md` table to `evals/<skill>/runs/`, which git ignores. The table shows each case's hard verdicts and its soft count separately. The runner works out both from the grader's per-check results and the case's labels, so `--regrade <run folder>` can rescore saved grades after a label change without starting new sessions. It writes `results-regraded.md` beside the original. After a run, add a short summary to `evals/<skill>/results/`, named for the skill commit.

## Open points

- Eval sessions have had web search since 2026-12-02, at Wenxiang's request, so results from that date are not like for like with earlier ones. Case snapshots carry made-up dates in 2027, while the web shows today's pages.
- Two runs per case is the agreed number. Three would catch more flakiness in judgment-heavy cases, at more cost.
- The checks were written with the skill in mind, so a few lean its way against plain Claude. Case 05 asks for "the final brief", which plain Claude is never told to write.
