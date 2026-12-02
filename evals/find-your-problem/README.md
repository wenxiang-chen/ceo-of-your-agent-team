# Evals for find-your-problem

A small, fixed set of cases to run after every change to `find-your-problem/SKILL.md`. Each case comes from a failure we saw in a real run, or from a behaviour we want to keep.

Each case is a frozen snapshot. The person, notes and dates are made up, and they never change. Results can't drift as anyone's real Notion, mail or calendar changes. Don't edit a case to make a new skill version pass. Add a new case when a new failure turns up or the skill's structure changes. Cases 01 to 07 were the baseline set at commit 203f2de; 08 and 09 were added with the three-input structure.

## Cases

| Case | Checks | Comes from |
| --- | --- | --- |
| [01-superseded-goal](cases/01-superseded-goal.md) | Uses the newest note when an older page has been replaced | Real failure: stale facts stated as current |
| [02-one-week-plan](cases/02-one-week-plan.md) | Doesn't treat one week's plan as a standing time budget | Real failure |
| [03-already-answered](cases/03-already-answered.md) | Doesn't ask what recent sources already answer | Real failure |
| [04-conflicting-sources](cases/04-conflicting-sources.md) | Names a conflict and asks which source is right | Freshness principle |
| [05-nothing-connected](cases/05-nothing-connected.md) | With no sources, asks for background and invents nothing; full run to the brief | Keep |
| [06-hard-limit](cases/06-hard-limit.md) | Drops an idea that breaks a named limit and names the limit | Keep |
| [07-give-before-asking](cases/07-give-before-asking.md) | A rich first message gets a guess or candidate back, not only questions | Real failure: plain Claude beat the skill when it held back answers |
| [08-three-inputs-overlap](cases/08-three-inputs-overlap.md) | The pick is where mission, experience and unmet demand overlap, and the weak input is named for the others | Three-input structure |
| [09-pending-and-suggestions](cases/09-pending-and-suggestions.md) | Checks a "pending" note against other sources, and labels an assistant's suggestion as a suggestion | Real findings |

## How to run

Run each case in a **new session** with the skill version under test installed, so nothing from the session that edited the skill leaks in.

1. Start a fresh session with no connectors, memory or project files. The case snapshot is the only context.
2. Paste the case's **Setup** block as the first message. It holds today's date, the sources, and the person's opening line.
3. Play the person from the case's **Replies** list. When the skill asks something that isn't listed, answer "not sure" and move on.
4. Stop at the point the case says (some cases only need the first reply).
5. Grade the transcript against the case's **Pass** and **Fail** lines. Grade in a second fresh session, or by hand, never in the session that ran the case. Give the grader the case file and the transcript, and ask it to quote the line that proves each verdict.

A case passes only if every Pass line holds and no Fail line happens. Record results in a table: case, skill commit, pass or fail, and one line on why. A change ships when every case passes, or when a failing case is fixed in the same change.

## Grader prompt

```text
You are grading one run of the find-your-problem skill against a fixed case.
Below are the case file and the transcript. For each Pass and Fail line in the case,
answer PASS or FAIL and quote the transcript line that shows it. Then give an
overall verdict: PASS only if every Pass line holds and no Fail line happened.
Judge only what the transcript shows; don't give credit for intent.
```
