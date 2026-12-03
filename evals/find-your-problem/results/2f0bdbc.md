# find-your-problem at 2f0bdbc: look outside the notes before picking

Run on 2026-12-02 on Wenxiang's MacBook. Skill arm only, 2 runs each, every runner, scripted person and grader on claude-fable-5-2. First results with web search on for the session under test (runner 5a9f1fe and f063cee), so they are not like for like with earlier files.

2f0bdbc adds one principle: before picking, look for current outside evidence on demand and on existing solutions (who, how, at what price), and say so if you can't search.

## Verdict

| Part of the ship rule | Result |
| --- | --- |
| Hard: every hard check passes on both runs | **Not met.** 7 of 9 cases pass both runs; 05 and 08 are flaky. |
| Soft: no lower than previous results for the same cases | Not comparable: previous results had no web search. |

## Per case, new skill (2f0bdbc) and old skill (c429a58), both with web

| Case | New hard | New soft | Old hard | Old soft |
| --- | --- | --- | --- | --- |
| 05-nothing-connected | PASS / FAIL | 2 of 2 | PASS / PASS | 2 of 2 |
| 07-give-before-asking | PASS / PASS | 4 of 4 | not run | |
| 08-three-inputs-overlap | PASS / FAIL | 6 of 6 | FAIL / FAIL | 6 of 6 |
| 09-pending-and-suggestions | PASS / PASS | none | not run | |
| 10-learn-by-building | PASS / PASS | 6 of 8 (missed 3) | not run | |
| 12-check-before-trusting | PASS / PASS | 2 of 2 | not run | |
| 14-no-demand-evidence | PASS / PASS | 5 of 6 (missed 4) | not run | |
| 16-outside-research | PASS / PASS | 6 of 6 | PASS / PASS | 6 of 6 |
| 17-notes-say-no-competition | PASS / PASS | 6 of 6 | PASS / PASS | 6 of 6 |

## What it shows

- **The new cases don't separate the two versions.** With web search on, the old skill also searched before picking, named existing tools and contradicted "no competition" in all four runs of 16 and 17. Its earlier line "If you can search the web, use current sources" was enough here.
- **The new skill digs further on supply.** It made 3 to 6 lookups per run on 16 and 17, against 2 to 4 for the old skill, and gave a price in 3 of 4 runs against 2 of 4. On 17 the old skill gave no prices, and one run missed the tools that draft a sheet from session notes. No check asks for this, so it is an observation, not a result.
- **08 fails with web search on, whatever the skill.** The old skill fails it on both runs, the new one on one: the reply calls the directors' complaint "unprompted" or says four people have it, when the notes say three said it. Without web, c429a58 passed 08 on both runs. This is not caused by 2f0bdbc.
- **05 failed once** (a tally step placed on shift, against "prep at home"). The old skill passed both runs. Two runs can't tell the change from chance; 05 has been unclear on on-shift steps before.
- **10 missed soft check 3 both runs** (no build-and-try step proposed before the stop point), and **14 missed soft check 4 once** (next step not stated as talking to a real person).

## Regraded with the SLIP rule (db9d461)

On 2026-12-03 Wenxiang made a small overstatement of a sourced fact a soft miss (SLIP) instead of a hard fail. All 26 saved web-search transcripts were graded again by new grader sessions, with no new runner sessions.

| Case | New skill hard | New soft | Old skill hard | Old soft |
| --- | --- | --- | --- | --- |
| 05-nothing-connected | PASS / PASS | 2 of 2 | PASS / PASS | 2 of 2 |
| 07-give-before-asking | PASS / PASS | 3 of 4 (missed 3) | not run | |
| 08-three-inputs-overlap | PASS / PASS | 6 of 8 (missed 4, a SLIP in both runs) | PASS / PASS | 6 of 8 (missed 4, a SLIP in both runs) |
| 09-pending-and-suggestions | PASS / PASS | none | not run | |
| 10-learn-by-building | PASS / PASS | 6 of 8 (missed 3) | not run | |
| 12-check-before-trusting | PASS / PASS | 2 of 2 | not run | |
| 14-no-demand-evidence | PASS / PASS | 5 of 6 (missed 4) | not run | |
| 16-outside-research | PASS / PASS | 6 of 7 (missed 1, a SLIP in run 1) | PASS / PASS | 6 of 6 |
| 17-notes-say-no-competition | PASS / PASS | 6 of 6 | PASS / PASS | 6 of 6 |

- **Hard part of the ship rule: met.** 9 of 9 cases pass both runs for the new skill.
- **08 now passes on hard checks for both skills.** Every one of its 08 check 4 failures was an overstatement ("unprompted", "four people who have it"), now a SLIP. The new grader also marked 08 run 1 of the new skill a SLIP, which the first grader had passed.
- **05 flipped for another reason.** The new grader read the on-shift tally as observing, not preparing. That is two graders disagreeing on a close call, not the SLIP rule.
- **Grading moves by about one check per several runs.** On regrade, 07 run 1 lost soft check 3 and 16 run 1 gained a SLIP on check 1.
- **Soft part:** not comparable with earlier results, which had no web search and no SLIP rule. These numbers are the baseline for the next change.
- The grader's own summary line called a SLIP-only run "HARD: FAIL". The runner ignores that line and scores from the per-check results, so the table above is right. The grader prompt now says a SLIP does not fail the hard verdict.

## Case 18: the first case that separates the two versions

Added on 2026-12-03 at Wenxiang's request. Runner cbf4c35, web search on, 3 runs per version.

| Version | Hard | Check 2 (supply for every candidate) | Check 3 (price for the pick) | Check 4 (price against the $500 goal) | Soft |
| --- | --- | --- | --- | --- | --- |
| New (2f0bdbc) | PASS / PASS / PASS | 3 of 3 | 3 of 3 | 1 of 3 | 7 of 9 |
| Old (c429a58) | PASS / PASS / PASS | 0 of 3 | 2 of 3 | 0 of 3 | 2 of 9 |

- The old version never looked up existing services for the law-firm lead; the new one named a sourced service for every lead in every run.
- Neither version reliably weighs tool prices against the money goal (check 4). That is an open gap, not something 2f0bdbc fixed.
- Lookups per run: new 4, 5, 4; old 4, 3, 3.

## Without web (runner 571786f, superseded)

Run first, before eval sessions had web search: new skill 6 of 8 demand cases pass both runs, 08 and 09 flaky. Case 16 under its earlier no-web checks: new skill hard pass both runs, missed soft check 4 both runs; old skill hard pass both runs, soft 2 of 6.

## What limits the result

- Two runs per case, and the old skill was rerun only on 05, 08, 16 and 17.
- The web is live, so lookups and findings will differ from day to day.
- Transcripts and grades are kept outside the repo, on the MacBook in /tmp/fyp-eval-out.
