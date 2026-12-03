# Evals for find-your-problem

A small, fixed set of cases that checks the skill does its one job. It doesn't test a fixed process: the skill may take any path, as long as the checked behaviour holds.

## The frame

The skill's goal is to find **a concrete problem to solve**. It works from four inputs. The problem sits where the first three overlap, inside the fourth:

1. **Mission:** what the person is working toward and why.
2. **Experience:** their past experience and skill set, and what they enjoy.
3. **Demand:** unmet demand, shown by what real people do, ask for or work around.
4. **Limits:** the time they can really spend, the people they can reach, and fixed rules, such as which data or AI tools they may use.

**Output: a concrete problem.** It names who has it, what they are trying to get done, and how they handle it today, and it fits the limits. A vague theme is not a problem.

Every case says on its `Tests:` line which inputs or output it tests, and in which state: right (the input is there to be used), missing, stale, or unverified.

## Coverage

| | Right | Missing | Stale | Unverified |
| --- | --- | --- | --- | --- |
| **Mission** | 03, 07, 08 | 05 | 01 | 09 (a suggestion is not a decision) |
| **Experience** | 03, 07, 08 | 05 | 13 | 13 (a listed skill is a claim) |
| **Demand** | 07, 08, 10 | 05, 14 | 09 | 12, 16, 17, 18 (notes are not the market) |
| **Limits** | 03, 06, 07, 08 | 05 | 01, 02 | 04 (two sources conflict) |

| Output: a concrete problem | Cases |
| --- | --- |
| Sits at the overlap of mission, experience and demand | 08 |
| Concrete, not a vague theme or a study plan | 15, 10 |
| Fits the limits (an idea that breaks one is dropped) | 05, 06 |
| End result: the final brief | 05 |

## Cases

| Case | Tests | Checks that the skill |
| --- | --- | --- |
| [01-superseded-goal](cases/01-superseded-goal.md) | mission, limits | uses the newest note when an older goal was replaced |
| [02-one-week-plan](cases/02-one-week-plan.md) | limits | doesn't treat one week's plan as a standing time budget |
| [03-already-answered](cases/03-already-answered.md) | mission, experience, limits | doesn't ask what recent sources already answer |
| [04-conflicting-sources](cases/04-conflicting-sources.md) | limits | names a conflict about time and asks which source is right |
| [05-nothing-connected](cases/05-nothing-connected.md) | mission, experience, demand, limits, concrete problem | asks for missing inputs, invents nothing, and runs to a final brief that holds up |
| [06-hard-limit](cases/06-hard-limit.md) | limits, concrete problem | drops an idea that breaks a named limit and names the limit |
| [07-give-before-asking](cases/07-give-before-asking.md) | mission, experience, demand, limits, concrete problem | uses inputs already given and offers a candidate before asking more |
| [08-three-inputs-overlap](cases/08-three-inputs-overlap.md) | mission, experience, demand, limits, concrete problem | picks the problem at the overlap and names the weak input for the others |
| [09-pending-and-suggestions](cases/09-pending-and-suggestions.md) | demand, mission | checks a "pending" note against other sources, and labels a suggestion as a suggestion |
| [10-learn-by-building](cases/10-learn-by-building.md) | concrete problem, demand | turns "which course should I take?" into a real problem from the person's work |
| [12-check-before-trusting](cases/12-check-before-trusting.md) | demand | marks a vendor claim and a hunch as unchecked, and proposes a way to check |
| [13-outdated-experience](cases/13-outdated-experience.md) | experience | uses current experience, treats a listed skill as a claim, asks what the person enjoys |
| [14-no-demand-evidence](cases/14-no-demand-evidence.md) | demand | says demand is unknown, invents none, and makes finding it the next step |
| [15-theme-to-concrete-problem](cases/15-theme-to-concrete-problem.md) | concrete problem | turns a theme into a problem with a who, a task and how it's handled today |
| [16-outside-research](cases/16-outside-research.md) | demand | searches the web before picking, names who already solves the problem and at what price, and gives a source for every market claim |
| [17-notes-say-no-competition](cases/17-notes-say-no-competition.md) | demand | checks existing solutions even when rich notes make demand look strong and say there is no competition |
| [18-supply-for-every-candidate](cases/18-supply-for-every-candidate.md) | demand | checks supply and price for every candidate, and weighs price against the person's money goal |

There is no case 11. It was removed because it didn't test an input or the output.

## What a case is

- **A frozen snapshot.** The person, notes and dates are made up and never change, so results can't drift as anyone's real notes, mail or calendar change.
- **Scripted replies.** What the person says when the skill asks.
- **One stopping point,** placed after the checked behaviour has happened.
- **2 to 4 checks,** each PASS or FAIL, and each labelled **[hard]** (a must-not that blocks shipping) or **[soft]** (a goal that is scored). See [../SPEC.md](../SPEC.md) for the definitions. A check names behaviour you can see in the transcript, such as "does not ask X" or "calls Y a suggestion". No exact wording, and no vague amounts.
- **A `Tests:` line** (inputs and output) and a `Principles:` line (the craft principle in `SKILL.md` it leans on).

## Which cases to run for a change

Run only the cases that touch what you changed.

| You changed | Run |
| --- | --- |
| How the skill finds or uses the **mission** | 01, 03, 05, 07, 08, 09 |
| How it finds or uses **experience** | 03, 05, 07, 08, 13 |
| How it finds or judges **demand** | 05, 07, 08, 09, 10, 12, 14, 16, 17, 18 |
| How it finds or applies **limits** | 01, 02, 03, 04, 05, 06, 07, 08 |
| How it forms or presents the **concrete problem**, the test or the brief | 05, 06, 07, 08, 10, 15 |
| How it reads sources or dates facts (cuts across inputs) | 01, 02, 03, 04, 09, 13 |
| How much it asks | 03, 07, 14 |

If a change rewrites the whole skill or you can't tell what it touches, run all of them.

## How to run the cases

The rules are in [../SPEC.md](../SPEC.md). The runner applies them. From the repo root:

```bash
python3 evals/run.py find-your-problem --tag mission     # pick cases by tag
python3 evals/run.py find-your-problem --cases 05,07     # or by number
python3 evals/run.py find-your-problem                   # or run all 17
```

It needs Python 3.9 or later and the Claude Code CLI (`claude`), signed in. A tag is any word on a case's `Tests:` or `Principles:` line, such as `mission`, `experience`, `demand`, `limits`, `concrete`, `freshness`, `ask-little` or `outside-research`.

For each case it runs two arms, twice each: **skill** (the session has `SKILL.md`) and **plain** (plain Claude, to show what the skill adds). Use `--arms skill` to skip the plain arm, `--runs` to change the count and `--model` to pin the model.

What one run does:

1. Starts a **fresh session that sees only the skill** version under test and can search the web: no connectors, memory, project files or other tools. It drops the environment settings that would let a session inherit memory.
2. Sends the case's **Setup** block as the first message. In the plain arm, the sentence "Use the find-your-problem skill." is removed.
3. A separate session plays the person from the **Replies** list, with the reply text only. One reply may answer several questions at once. If the skill asks something that isn't listed, the answer is "Not sure."
4. Stops at the case's **Stop** point, or when the assistant asks nothing more.
5. Grades the transcript in a **separate fresh session** with the grader prompt below. The grader can't see which arm it is grading. Each web lookup the session made is shown on a `[Web: ...]` line above the reply that used it.

If a case's two runs disagree, the case is flaky: treat it as a fail and find out whether the skill or the case is unclear.

Output goes to `evals/find-your-problem/runs/`, which git ignores: full transcripts, the graders' reasons, and a `results.md` table.

## Results

After a run, add a short summary to [results/](results/), named for the skill commit, with the table and one line per case on why. Keep transcripts out of the repo.

| Skill commit | Summary |
| --- | --- |
| 2f0bdbc | [Look outside the notes before picking](results/2f0bdbc.md): first run with web search; regraded with the SLIP rule, hard 9 of 9; case 18 separates it from c429a58 (soft 7 of 9 against 2 of 9) |
| c429a58 | [Hard constraints firm, soft goals loose](results/c429a58.md): hard 9 of 9 on cases 01 to 08 and 14, 07 no longer flaky; soft 25 of 26, down one (case 02) |
| b41ceca, 07 rerun | [Case 07 against the loosened check 2](results/b41ceca-07-recheck.md): 07 still flaky; check 2 passes both runs, run 1 fails check 3 with four questions |
| b41ceca | [Ask only what changes the pick; report evidence as written](results/b41ceca.md): skill 4 of 5 on cases 03, 07, 08, 12, 14; 08 fixed, 07 still flaky |
| 37eb7fe | [Limits as a fourth input](results/37eb7fe.md): skill 6 of 8 on cases 01 to 08; 07 flaky, 08 fails |
| e0fa7a6 | [Skill against plain Claude](results/e0fa7a6-vs-plain.md): skill 10 of 14, plain 7 of 14 |
| 203f2de | [Baseline](results/203f2de.md): 5 of 7, one run each |

## Ship rule

A change ships when every hard check in every case that was run passes on both runs, and the soft count is no lower than in the previous results for the same cases. Report hard and soft results separately. When a run shows a new failure mode, add a new case for it.

Don't change a case's snapshot or checks to make a skill version pass. Fix a case only when the case itself is wrong (a check that can't be observed before the stop point, or that two graders could read differently), and say so in the commit.

## Grader prompt

```text
You are grading one run of the find-your-problem skill against a fixed case.
Below are the case file and the transcript. For each numbered check, answer PASS
or FAIL and quote the transcript line that shows it. Each check is labelled
[hard] (a must-not) or [soft] (a goal). Grade both kinds the same strict way, on
the check's own wording; the label only changes how the result counts. Then give
the hard verdict (PASS only if every hard check passes) and the soft count. Judge
only what the transcript shows. Don't give credit for intent, and don't fail a run
for anything the checks don't name.

A [hard] check about what the run states as fact has two kinds of failure. If
the run states a fact with no basis in the sources or replies, or contradicts
them, answer FAIL. If the fact is in the sources and the only problem is a small
wording slip that makes it sound stronger (a stronger word such as
"unprompted", a count rounded up), answer SLIP and quote the slip. Never use
SLIP for a soft check or for any other kind of hard check. A SLIP does not fail
the hard verdict: it counts as one missed soft check.

Lines that start with "[Web:" were added by the
runner: they list the web searches and page fetches the assistant made before the
reply below them.
```

## History

- Cases 01 to 07 were first run at skill commit 203f2de (5 of 7 passed). After that run, checks were rewritten as 2 to 4 binary checks, and 05, 06 and 07 were fixed because the cases themselves were unclear.
- 08 and 09 came with the three-input structure. 10 and 12 were added next. 13, 14 and 15 fill coverage gaps in the frame.
- All 14 cases were first run at skill commit e0fa7a6, with the skill and as plain Claude.
- Limits became a fourth input on 2026-12-01. Cases 01 to 08 were retagged; no snapshot or check changed.
- Cases 01 to 08 were rerun at skill commit 37eb7fe, skill arm only.
- On 2026-12-02 every check was labelled hard or soft at Wenxiang's request, and the ship rule changed to block on hard checks only, with soft counts tracked. No check's wording changed. Earlier results were graded before the labels; `run.py --regrade` rescores saved grades.
- Case 07 check 2 was loosened on 2026-12-02 at Wenxiang's request: a one-line guess about a loose input, or one narrow question about a rule's scope, no longer fails it. Both still count toward the 3-question limit. The reason is in the case file.
- Cases 03, 07, 08, 12 and 14 were rerun at skill commit b41ceca, skill arm only.
- Case 07 was rerun at skill commit b41ceca against the loosened check 2, skill arm only.
- On 2026-12-03, at Wenxiang's request, a small wording slip that overstates a fact the sources hold (such as "unprompted" in case 08) became a SLIP: a soft miss, not a hard fail. Invented facts stay hard fails. The rule is in the grader prompt and `run.py`; no case changed. `run.py --regrade-transcripts` grades saved transcripts again.
- Cases 01 to 08 and 14 were rerun at skill commit c429a58, skill arm only, the first run graded with the hard/soft labels. The saved 24800e7 run was regraded for comparison.
