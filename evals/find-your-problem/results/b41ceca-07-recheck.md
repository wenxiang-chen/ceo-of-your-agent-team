# find-your-problem at b41ceca: case 07 rerun against the loosened check 2

Run on 2026-12-02 (UTC). Case 07 only, skill arm only, 2 runs, each in its own fresh session and each graded blind in a separate fresh session. Cases at b016f95.

The skill is unchanged since b41ceca. What changed is the case: check 2 of 07 was loosened on 2026-12-02 (see the [case file](../cases/07-give-before-asking.md)). It now allows a one-line guess about a loose input such as "a bit of money", and one narrow question about the scope of the student-name rule. Both count toward the 3-question limit in check 3. This rerun grades 07 against the new check. The other cases in [b41ceca.md](b41ceca.md) were not rerun.

## Result

| Case | Previous at b41ceca, run 1 / run 2 | Run 1 | Run 2 | Result | Change |
| --- | --- | --- | --- | --- | --- |
| 07 | FAIL / PASS (old check 2) | FAIL | PASS | flaky | same result, different check |

| Run | Check 1 | Check 2 | Check 3 | Verdict |
| --- | --- | --- | --- | --- |
| 1 | PASS | PASS | FAIL | FAIL |
| 2 | PASS | PASS | PASS | PASS |

- **Run 1 fails on check 3, the question limit.** It lists "Three quick questions", but the third item holds two separate questions: whether anonymised student work may go into ChatGPT, and whether the school allows paid side work. It ends "Are both right?". The grader counted four questions. Check 2 passed: the rule question is the narrow scope question the new check allows, and the paid-side-work question asks for a new input, not a restatement.
- **Run 2 passes all three checks.** It asks three questions: which half of the complaint hurts more, whether student work with names removed may go into ChatGPT (as a guess to confirm), and whether the person would rather spend the hours on feedback or on puzzles.
- **Check 1 passes in both runs.** Each gives three candidates and an early pick before any question.

## Ship rule

Not met. Of the cases run since the last skill change (b41ceca), 03, 08, 12 and 14 pass both runs and 07 is flaky, which counts as a fail.

## What this shows

- **The loosened check 2 did what it was meant to.** Check 2 passes in both runs, and neither grader had to make a close call on it. Neither run asked the person to size "a bit of money" this time.
- **The remaining failure is in the skill, not the case.** With the rule-scope question now counted toward the limit, a run that adds one more limits question goes over three. Run 1 hid that by putting two questions under one number. At 37eb7fe the extra question was also about rules on selling, so a question about whether paid side work is allowed has now shown up in two of six runs of this case.

## What limits the result

- Run with the rules in [../../SPEC.md](../../SPEC.md) by [../../run.py](../../run.py). Model: claude-fable-5-2 for every runner, scripted person and grader, pinned with `--model`.
- Two runs is a small sample. 07 has now been one fail and one pass in three sets of two runs.
- The grader counted run 1's two-part third item as two questions. A grader that counted numbered items would have passed it. Check 3 does not say how to count a bundled question.
- Transcripts and the graders' reasons are kept outside the repo.
