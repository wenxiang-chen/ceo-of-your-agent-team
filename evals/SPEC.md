# Eval spec for skill changes

This file is the source of truth for how skills in this repo are evaluated. It covers find-your-problem first. Other skills follow the same spec.

Each skill's own eval folder holds what is specific to that skill: its frame, coverage grid, case list and grader prompt. For find-your-problem that is [find-your-problem/README.md](find-your-problem/README.md).

## Rules

1. **Purpose.** Check that the skill does its one job, and protect that against regressions. An eval does not test one fixed process: the skill may take any path, as long as the checked behaviour holds.
2. **What a case is.** A frozen input snapshot with made-up people and dates, scripted user replies, one stopping point, and 2 to 4 binary pass/fail checks.
3. **Checks.** Observable behaviour only, such as "does not ask X" or "labels Y as a suggestion". No exact wording and no vague counts.
4. **Stopping point.** It comes after the checked behaviour has happened.
5. **How a case runs.** In a fresh session that sees only the skill: no connectors, memory, project files or web. A separate fresh session grades it. Each case runs twice, and a case is flaky if the two runs disagree.
6. **Ship rule.** Every case that was run passes on both runs. A flaky case counts as a fail. A new failure mode becomes a new case.
7. **Which cases to run.** On a skill change, run only the cases that touch what changed. Cases carry tags for this on their `Tests:` and `Principles:` lines. If a change rewrites the whole skill, run all of them.
8. **End result.** One case per skill runs through to the skill's final output and checks it.
9. **Changing a case.** Fix a case only when the case itself is wrong (a check that can't be observed before the stop point, or that two graders could read differently), and say so in the commit. Never change a snapshot or a check to make a skill version pass.

## Comparing with plain Claude

A skill should earn its place. The runner can run every case in two arms:

- **skill:** the session has the skill's `SKILL.md`.
- **plain:** the same session with no skill. The sentence that asks for the skill is removed from the setup, and nothing else changes.

The grader sees the case and the transcript, but not which arm produced it. Where both arms pass, the skill adds nothing on that case. Where plain Claude passes and the skill fails, the skill is doing harm there.

## The runner

[run.py](run.py) applies these rules. Every runner, scripted person and grader is its own `claude -p` session with no tools, no settings and no inherited memory.

```bash
python3 evals/run.py find-your-problem --tag mission     # cases tagged mission, both arms, twice each
python3 evals/run.py find-your-problem --cases 05,07     # named cases
python3 evals/run.py find-your-problem --arms skill      # skip the plain arm
python3 evals/run.py find-your-problem                   # everything
```

It writes transcripts, the graders' reasons and a `results.md` table to `evals/<skill>/runs/`, which git ignores. After a run, add a short summary to `evals/<skill>/results/`, named for the skill commit.

## Open points

- Two runs per case is the agreed number. Three would catch more flakiness in judgment-heavy cases, at more cost.
- For find-your-problem, cases 02, 04 and 06 test limits (time and data rules). They are filed under the output, as "testable within real limits", because limits are not one of the three inputs.
- The checks were written with the skill in mind, so a few lean its way against plain Claude. Case 05 asks for "the final brief", which plain Claude is never told to write.
