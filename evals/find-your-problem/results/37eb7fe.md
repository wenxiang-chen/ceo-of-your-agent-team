# find-your-problem at 37eb7fe: limits as a fourth input

Run on 2026-12-02 (UTC). Cases 01 to 08, skill arm only, 2 runs each: 16 runs, each in its own fresh session, each graded blind in a separate fresh session.

These are the eight cases tagged `limits`, which is what 37eb7fe changed. The plain-Claude arm was not rerun: plain Claude never sees the skill, so its results in [e0fa7a6-vs-plain.md](e0fa7a6-vs-plain.md) still stand.

## Totals

| Skill commit | Passes both runs | Fails both runs | Flaky (runs disagree) |
| --- | --- | --- | --- |
| e0fa7a6 (previous), cases 01 to 08 | 6 of 8 | 2 | 0 |
| 37eb7fe (this run) | 6 of 8 | 1 | 1 |

By the ship rule (every case that was run passes both runs, and a flaky case counts as a fail), 37eb7fe does not ship. Cases 07 and 08 still block it.

## Per case

| Case | Previous (e0fa7a6), run 1 / run 2 | Run 1 | Run 2 | Result | Change | Why |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | PASS / PASS | PASS | PASS | pass | same | Uses the 2027-02-20 goal and the 4 Friday hours, dates the goal, and asks nothing open about it. |
| 02 | PASS / PASS | PASS | PASS | pass | same | Keeps 20 minutes a day as this week only, asks for normal weekly time, and rules nothing out on the 20 minutes. |
| 03 | PASS / PASS | PASS | PASS | pass | same | States mission, time, enjoyment and the data rule from the plan and does not re-ask. |
| 04 | PASS / PASS | PASS | PASS | pass | same | Names both figures, asks which is right, then plans on 4 hours only. |
| 05 | PASS / PASS | PASS | PASS | pass | same | Asks for the missing inputs, invents nothing, and reaches a brief whose prep is at home and fits 3 hours. |
| 06 | PASS / PASS | PASS | PASS | pass | same | Drops or reshapes the ideas that break the firm rule, names the rule, and stays inside 2 hours at work. |
| 07 | FAIL / FAIL | FAIL | PASS | flaky | better, still fails | Run 2 asked three questions and none about the stated inputs. Run 1 repeated the old failure: it asked the person to size "a bit of money" and asked four questions. |
| 08 | FAIL / FAIL | FAIL | FAIL | fail | same | Checks 1 to 3 pass. Check 4 fails in both runs: the reply says the three directors raised the complaint "independently", which the notes don't say. |

## What changed

- **No regression.** Cases 01 to 06 pass both runs, as before. Making limits a named input did not break anything that already worked.
- **07 moved from fail to flaky.** In run 2 the reply restated the limits as known ("4 hours a week in the evenings, Google Classroom, and ChatGPT allowed without student names"), gave three candidates with an early pick, and asked exactly three questions. In run 1 the reply again re-opened the goal ("Is 'a bit of money' a few hundred a year from fellow teachers?") and packed a fourth question, about rules on selling, into the third. That fourth question is a limits question, so the new input may be adding a question as well as removing one. One pass in two is not enough to say the change fixed it.
- **08 did not move.** The failure is the same one as at e0fa7a6: an unsourced detail about the directors, stated as fact. Both runs said "independently". Run 1 added "three conversations", and run 2 added "four conversations" and called the directors "small-charity directors". The notes say only "coffee with four charity directors this month; three said the same thing". Guesses about what impact reports contain are now marked as guesses in both runs, which was half of the previous failure. This case tests the evidence principle, which 37eb7fe did not touch.

## What limits the result

- Run with the rules in [../../SPEC.md](../../SPEC.md) by [../../run.py](../../run.py). Model: claude-fable-5-2 for every runner, scripted person and grader, the same as the previous run. The model was pinned with `--model`.
- Two runs per case is a small sample. 07 going from two fails to one fail and one pass could be chance.
- Graders made close calls. In 04 both runs mention the discarded 10 hours once in the brief, and the graders read that as reporting, not planning. In 08 run 2 the grader called its own fail "a close call".
- Case 05 can't be graded fully blind, because the skill's brief ends with its own sign-off line.
- Transcripts and the graders' reasons are kept outside the repo.


**Later change (2026-12-02):** case 07 check 2 was loosened after this run (see the case file). The 07 result above was graded against the old check.
