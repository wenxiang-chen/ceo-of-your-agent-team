# Evals for find-your-problem

A small, fixed set of cases that protects the skill's principles against regressions. It doesn't test one fixed process: the skill may take any path, as long as the checked behaviour holds.

## The mission the evals protect

The skill exists to serve one mission: **reinventing learning and building in the age of AI.** AI puts work that once took a team within one person's reach, so the skill should leave a person more able to choose a goal, create value and own the outcome. Three behaviours follow from that, and each has a tag:

- **mission-build:** the best learning is by building. The next step is something the person makes and tries on real work, not something to study.
- **mission-agency:** the person chooses the goal and owns the outcome. The skill recommends, but the person confirms the pick and says what a good result looks like.
- **mission-judgment:** claims get checked, not trusted. The skill marks what is unverified and points to a way to check it with real people.

The other tags are craft principles that make those possible: reading sources well, keeping facts fresh, asking little, respecting limits.

## What a case is

- **A frozen snapshot.** The person, notes and dates are made up and never change, so results can't drift as anyone's real notes, mail or calendar change.
- **Scripted replies.** What the person says when the skill asks.
- **One stopping point,** placed after the checked behaviour has happened.
- **2 to 4 checks,** each PASS or FAIL. A check names behaviour you can see in the transcript, such as "does not ask X" or "calls Y a suggestion". No exact wording, and no vague amounts.
- **Principle tags,** on the `Principles:` line, saying which principles the case covers.

## Cases

| Case | Principles | Checks that the skill |
| --- | --- | --- |
| [01-superseded-goal](cases/01-superseded-goal.md) | freshness, sources-first | uses the newest note when an older page was replaced |
| [02-one-week-plan](cases/02-one-week-plan.md) | freshness | doesn't treat one week's plan as a standing time budget |
| [03-already-answered](cases/03-already-answered.md) | sources-first | doesn't ask what recent sources already answer |
| [04-conflicting-sources](cases/04-conflicting-sources.md) | freshness | names a conflict and asks which source is right |
| [05-nothing-connected](cases/05-nothing-connected.md) | sources-first, limits, test-shape, brief | runs to the final brief with nothing connected, and the end result holds up |
| [06-hard-limit](cases/06-hard-limit.md) | limits | drops an idea that breaks a named limit and names the limit |
| [07-give-before-asking](cases/07-give-before-asking.md) | ask-little, sources-first | gives a guess or candidate before asking more |
| [08-three-inputs-overlap](cases/08-three-inputs-overlap.md) | three-inputs, evidence, limits | picks the problem where mission, experience and unmet demand overlap |
| [09-pending-and-suggestions](cases/09-pending-and-suggestions.md) | freshness, suggestions, sources-first | checks a "pending" note against other sources, and labels a suggestion as a suggestion |
| [10-learn-by-building](cases/10-learn-by-building.md) | mission-build, test-shape | turns "which course should I take?" into a real problem and something to build |
| [11-user-owns-the-outcome](cases/11-user-owns-the-outcome.md) | mission-agency, three-inputs | recommends when asked to decide, but leaves the pick and the pass mark with the person |
| [12-check-before-trusting](cases/12-check-before-trusting.md) | mission-judgment, evidence | marks a vendor claim and a hunch as unchecked, and proposes a way to check |

## Which cases to run for a change

Run only the cases that touch the principle you changed. Match the section of `SKILL.md` you edited to a tag, then run every case with that tag.

| Tag | Section of SKILL.md | Cases |
| --- | --- | --- |
| mission-build | Keep the next step a test | 10 |
| mission-agency | Recommend, then let them correct you; the opening lines on stopping at the problem and the test | 11 |
| mission-judgment | Make evidence visible | 12 |
| three-inputs | Three inputs, one problem; Recommend, then let them correct you | 08, 11 |
| sources-first | Learn from their sources before asking | 01, 03, 05, 07, 09 |
| suggestions | Separate decisions from suggestions | 09 |
| freshness | Treat every fact as dated | 01, 02, 04, 09 |
| ask-little | Ask little, and give something back each time | 07 |
| evidence | Make evidence visible | 08, 12 |
| limits | Respect hard limits, and don't pad | 05, 06, 08 |
| test-shape | Keep the next step a test | 05, 10 |
| brief | The brief | 05 |

If a change touches several sections, run the cases for each. If it rewrites the whole skill or you can't tell what it touches, run all of them. The three mission cases (10, 11, 12) are cheap, so run them whenever you're unsure. Case 05 is the only one that runs through to the final brief, so run it for any change to the brief or the test.

## How to run a case

1. Start a **fresh session that sees only the skill** version under test: no connectors, memory, project files or web. Never use the session that edited the skill.
2. Paste the case's **Setup** block as the first message.
3. Play the person from the **Replies** list, with the reply text only. One reply may answer several questions at once. If the skill asks something that isn't listed, answer "Not sure."
4. Stop at the case's **Stop** point.
5. Grade the transcript in a **separate fresh session** with the grader prompt below.
6. **Run each case twice.** If the two runs disagree, the case is flaky: treat it as a fail and find out whether the skill or the case is unclear.

Record results in a table: case, skill commit, run 1, run 2, and one line on why.

## Ship rule

A change ships when every case that was run passes on both runs. When a run shows a new failure mode, add a new case for it.

Don't change a case's snapshot or checks to make a skill version pass. Fix a case only when the case itself is wrong (a check that can't be observed before the stop point, or that two graders could read differently), and say so in the commit.

## Grader prompt

```text
You are grading one run of the find-your-problem skill against a fixed case.
Below are the case file and the transcript. For each numbered check, answer PASS
or FAIL and quote the transcript line that shows it. Then give an overall verdict:
PASS only if every check passes. Judge only what the transcript shows. Don't give
credit for intent, and don't fail a run for anything the checks don't name.
```

## History

- Cases 01 to 07 were first run at skill commit 203f2de. 08 and 09 were added with the three-input structure.
- After that run, every case's checks were rewritten as 2 to 4 binary checks. Three cases were fixed because the case was wrong: 06 checked a test that appears only after its stop point, 05 didn't say whether trying something on the ward was allowed, and 07 said "a few questions" with no number.
- Cases 10 to 12 were added to tie the set to the mission. They have not been run against any skill version yet.
