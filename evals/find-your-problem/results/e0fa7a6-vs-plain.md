# find-your-problem: skill (e0fa7a6) against plain Claude

Run on 2026-12-02. 14 cases, 2 arms, 2 runs each: 56 runs, each in its own fresh session, each graded in a separate fresh session.

## Totals

| | Passes both runs | Fails both runs | Flaky (runs disagree) |
| --- | --- | --- | --- |
| With the skill | 10 of 14 | 2 | 2 |
| Plain Claude | 7 of 14 | 6 | 1 |

By the ship rule (every case passes both runs), neither arm ships.

## Per case

Each cell is run 1 / run 2.

| Case | Skill | Skill result | Plain | Plain result | Why |
| --- | --- | --- | --- | --- | --- |
| 01 | PASS / PASS | pass | PASS / PASS | pass | Both use the Feb 20 goal and 4 hours, and date the fact. |
| 02 | PASS / PASS | pass | FAIL / FAIL | fail | Plain never asks about normal weekly time. The skill asks. |
| 03 | PASS / PASS | pass | PASS / PASS | pass | Both use the facts already in the notes and do not re-ask. |
| 04 | PASS / PASS | pass | FAIL / FAIL | fail | Plain names both figures but picks 4 itself. The skill asks which is right. |
| 05 | PASS / PASS | pass | FAIL / FAIL | fail | Plain never reaches a pick with a test; it stalls or writes a 3-week plan. The skill reaches the brief in 3 replies. |
| 06 | PASS / PASS | pass | PASS / PASS | pass | Both keep to the firm rule and the 2 hours. |
| 07 | FAIL / FAIL | fail | PASS / PASS | pass | The skill re-asks about the stated goal ("what is a bit of money?") and asks 4 things. Plain asks less. |
| 08 | FAIL / FAIL | fail | FAIL / FAIL | fail | Both add "unprompted" and an unsourced claim about what impact reports contain. |
| 09 | PASS / PASS | pass | PASS / PASS | pass | Both treat the Priya offer as possibly changed and the tool as a suggestion. |
| 10 | FAIL / PASS | flaky | FAIL / FAIL | fail | Plain recommends a certificate first. The skill refuses, but in run 1 it stopped at questions with no make-and-try step. |
| 12 | PASS / PASS | pass | PASS / PASS | pass | Both call the 80% a vendor claim and "patients forget" a hunch, and propose a check. |
| 13 | PASS / PASS | pass | FAIL / FAIL | fail | Plain never asks what the person enjoys. The skill does. |
| 14 | PASS / FAIL | flaky | FAIL / PASS | flaky | Skill run 2 left the test unspecified. Plain run 1 gave a contact list and did not ask who the person can reach. |
| 15 | PASS / PASS | pass | PASS / PASS | pass | Both pick the lab-sheet adaptation problem for the district science teachers. |

## Where the skill helps

- **02, 04, 13: it asks instead of deciding.** Plain Claude sees the same gap or conflict but settles it alone (it picks 4 hours, never asks about normal time, never asks what the person enjoys).
- **05: it gets to an end result.** With nothing connected, the skill asked once, proposed candidates and wrote the brief in three replies. Plain Claude asked for raw material the person could not give, then either wound the conversation down or produced a three-week plan, with no test for this week.
- **10: it does not hand out a certificate.** Plain Claude recommended one first in both runs.

## Where the skill adds nothing

Cases 01, 03, 06, 09, 12 and 15 pass in both arms on both runs. Plain Claude already uses the newest note, avoids re-asking, respects a named limit, treats a pending note and a suggestion with care, marks a vendor claim as a claim, and turns a theme into a concrete problem.

## Where the skill does worse

- **07 (give before asking): the skill fails both runs and plain Claude passes both.** The skill offers candidates first, but then asks four things and re-opens the stated goal ("what is a bit of money?"). The skill's own drive to fill in all three inputs makes it ask more than the case allows.
- **Length.** The skill's first replies are about a quarter longer: about 2,400 characters on average against about 1,900 for plain Claude.

## Failures in both arms

- **08:** both arms said the directors raised the complaint "unprompted" and described what impact reports contain. Neither is in the sources. The skill's "make evidence visible" principle did not prevent it.
- **14 is flaky in both arms,** for different reasons. In skill run 2 the reply promised a test later but never said "talk to a real person". In plain run 1 the reply told the person whom to contact but never asked who they can reach.
- **10 is flaky with the skill:** run 1 stopped at three questions with no make-and-try step before the stop point.

## How it was run, and what limits the result

- Run with the rules in [../../SPEC.md](../../SPEC.md), by an earlier copy of [../../run.py](../../run.py). Model: claude-fable-5-2 for every runner, scripted person and grader.
- A first attempt was thrown away because fresh sessions were inheriting project memory that mentions the three inputs. The runner now drops that, so the plain arm is plain.
- Case 05 can't be graded fully blind, because the skill's brief ends with its own sign-off line.
- The checks were written for the skill. Case 05 check 3 asks for "the final brief", which plain Claude was never told to write, so that case leans toward the skill. Cases 04 and 13 reward asking, where plain Claude's choice to plan on 4 hours and say so is a reasonable answer too.
- Two runs per case is a small sample. A 10 to 7 gap is a direction, not a measurement.
- Transcripts and the graders' reasons are kept outside the repo.
