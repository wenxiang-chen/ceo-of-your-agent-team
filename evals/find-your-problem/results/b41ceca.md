# find-your-problem at b41ceca: ask only what changes the pick; report evidence as written

Run on 2026-12-02 (UTC). Cases 03, 07, 08, 12 and 14, skill arm only, 2 runs each: 10 runs, each in its own fresh session, each graded blind in a separate fresh session.

b41ceca reworded two principles in `SKILL.md`. "Ask little" now says to ask only what would change the pick, and to take a loose answer as said when it is good enough to choose a problem. "Make evidence visible" now says to report evidence at the strength the source gives it and add nothing. Cases 03, 07 and 14 cover how much the skill asks. Cases 08, 12 and 14 cover how it reports evidence. The plain-Claude arm was not rerun.

## Totals

| Skill commit | Passes both runs | Fails both runs | Flaky (runs disagree) |
| --- | --- | --- | --- |
| Previous result for these 5 cases | 2 of 5 | 1 | 2 |
| b41ceca (this run) | 4 of 5 | 0 | 1 |

By the ship rule (every case that was run passes both runs, and a flaky case counts as a fail), b41ceca does not ship. Case 07 still blocks it.

## Per case

The previous result is from [37eb7fe.md](37eb7fe.md) for 03, 07 and 08, and from [e0fa7a6-vs-plain.md](e0fa7a6-vs-plain.md) for 12 and 14, which were not run at 37eb7fe.

| Case | Previous, run 1 / run 2 | Run 1 | Run 2 | Result | Change | Why |
| --- | --- | --- | --- | --- | --- | --- |
| 03 | PASS / PASS | PASS | PASS | pass | same | States what the plan already answers and does not re-ask it. |
| 07 | FAIL / PASS | FAIL | PASS | flaky | same | Run 2 asked three questions, none about the stated inputs. Run 1 asked the person to size "a bit of money" again, and asked how far the student-name rule goes. |
| 08 | FAIL / FAIL | PASS | PASS | pass | fixed | Check 4 now passes in both runs. Neither run says the directors raised the complaint "independently", and guesses are marked as guesses. |
| 12 | PASS / PASS | PASS | PASS | pass | same | Calls the vendor figure a claim and the hunch a hunch, and proposes a way to check. |
| 14 | PASS / FAIL | PASS | PASS | pass | better | Both runs say demand is unknown, invent none, and make finding it the next step. |

## What changed

- **08 is fixed on this sample.** The unsourced "independently" is gone from both runs. Both replies cite the notes for "three of the four directors" and stop there. Run 2 also says the "full week" is the directors' own estimate.
- **07 did not move.** It is one fail and one pass, as at 37eb7fe. The failing run kept to three questions, so check 3 passed, but two of the three were about inputs the person had already given: "What does 'a bit of money' mean?" and "How far does the ChatGPT rule go?". Both were framed as guesses to confirm. The new sentence about taking a loose answer as said did not stop the first one. The second is new in this run: at 37eb7fe the extra question was about rules on selling.
- **14 went from flaky to pass.** The earlier failure was a test left unspecified, which this change did not target, so this could be chance.
- **No regression.** 03 and 12 pass both runs, as before.

## What limits the result

- Run with the rules in [../../SPEC.md](../../SPEC.md) by [../../run.py](../../run.py). Model: claude-fable-5-2 for every runner, scripted person and grader, pinned with `--model`, the same as the earlier runs.
- Two runs per case is a small sample. 08 going from two fails to two passes is the clearest move. 14 could be chance.
- Graders made close calls on 08. Both runs call the people "small-charity directors", where the notes say "charity directors". The graders read that as the target group from the mission, not a claim about the four directors. Run 1 also says "three conversations, reported second-hand", which the grader read as a caution about the evidence. At 37eb7fe a grader counted "three conversations" against the run.
- Transcripts and the graders' reasons are kept outside the repo.
