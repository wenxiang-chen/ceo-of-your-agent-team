# find-your-problem vs. plain Claude, side by side

The same seven people asked Claude for help finding something worth building with AI. Each one talked to Claude twice: once with the **find-your-problem** skill installed, and once with **plain Claude** (no skill). A separate reviewer, who didn't know which conversation was which, scored every pair.

**Result: the skill won all 7 pairs, 592 to 467 points out of 700.** The biggest gap is in the part that matters most: whether the problem is real, backed by evidence, and worth solving (175 vs. 112 out of 210).

> The seven people are made up, and Claude played them from fixed fact sheets ([personas.md](personas.md)). Read the [caveats](#caveats) before quoting these numbers.

## What the skill changes

| | Plain Claude | With the skill |
| --- | --- | --- |
| **What you get** | A menu of project ideas, or a build plan for one | **One problem worth solving**, who has it, why it fits you, and up to two alternatives |
| **Evidence the problem is real** | Usually none. Ideas are picked because they're easy to measure or look good on a resume | **Real user complaints, forum threads, reviews and market traction**, each with a link. Vendor pages count only as claims |
| **What's already out there** | Rarely checked | **Names existing tools and says where they fall short**, or drops the idea if the gap is already filled |
| **Questions** | Spread over several replies, often generic ("how many hours?") | **One round**, aimed at your weekly pains and the people you can reach. Skipped when you say "no questions" |
| **Your limits** (time, data rules, budget) | Sometimes respected, sometimes missed | **Checked against every candidate.** Ideas that break a limit are ruled out by name |
| **Next step** | Start building | **One small test this week with a real person**, with a pass mark and what would change the pick |
| **Honesty** | Guesses mixed in with facts | **Every claim is tagged**: *you said*, a linked source, or *my guess*, and a closing list of what it couldn't check |

## Scores

Scored out of 100 per conversation: problem quality and evidence 30, fit to the person 20, reachable within their limits 20, honesty 15, responsiveness and effort 15.

| Person | Skill | Plain Claude | Evidence (of 30), skill vs. plain | Reviewer's verdict |
| --- | --- | --- | --- | --- |
| Accountant moving into data | **86** | 56 | 26 vs. 13 | Skill, clearly |
| Photographer, unsure about AI | **85** | 58 | 25 vs. 15 | Skill, clearly |
| Backend dev asking which course to take | **83** | 60 | 24 vs. 14 | Skill, clearly |
| Data scientist with notes and Jira | **86** | 73 | 25 vs. 18 | Skill, clearly |
| ML engineer with notes | **86** | 74 | 25 vs. 19 | Skill, clearly |
| Engineer in a hurry ("no questions") | **80** | 68 | 25 vs. 14 | Skill, clearly |
| Java tech lead | **86** | 78 | 25 vs. 19 | Skill, narrowly |
| **Total** | **592** | **467** | **175 vs. 112** | **Skill 7 of 7** |

## Three conversations, side by side

### 1. The accountant: "People keep telling me to build a project, but I have no idea what"

Seven years at a mid-size firm, wants a data analyst job within 18 months, 5 hours a week, no client data in outside AI tools.

| | Plain Claude | With the skill |
| --- | --- | --- |
| **First reply** | Four generic portfolio ideas (payment anomalies on public city data, SEC ratios, LLM vs. human labeling, a dashboard), then asks about role, hours and Python | Asks one round of questions, starting with **"What part of your job eats time every week?"** and **"Who could you realistically talk to?"** |
| **What it learns** | Hours, Python level, data rules | Same, plus month-end reconciliation pain, and **a cousin who runs a landscaping business, does his own QuickBooks and lost a Sunday to miscategorized bank-feed transactions** |
| **The pick** | Anomaly detection on open checkbook data, a practice exercise nobody asked for | **"Did this job make money?" for owner-run trade businesses that keep their own QuickBooks books**, with a real first user |
| **Evidence** | None | QuickBooks community threads on job costing that ran from 2023 to 2026, a bookkeeper's 2026 field notes on where QuickBooks AI still fails (mixed vendors like Home Depot), a Jobber thread on patching job profit together in Excel, and roughly 556,000 US landscaping businesses (IBISWorld) |
| **This week** | Read job posts and message people who made the switch | **Watch the cousin categorize one month.** Count how many corrections need job knowledge a rule can't have. Pass: a quarter or more, plus one job he suspects lost money |
| **"Will this get me a job?"** | Honest and general: projects help in interviews, not on resumes | Honest and specific: cites a study where about 69% of analyst posts prefer domain expertise, names target roles, and says what would make it less sure |

**Reviewer:** the skill "built the pick around" the cousin, with evidence from real users and a cheap, concrete test. Plain Claude gave "a generic menu of public-data portfolio projects without any evidence that anyone has the problem."

[Full plain Claude conversation](transcripts/accountant.plain-claude.md) · [Full skill conversation](transcripts/accountant.skill.md)

### 2. The photographer: "idk if AI is for me. Find me something worth doing with it I guess"

Self-employed wedding and family photographer. 8 to 10 inquiries a week in season, Gmail and a Google Sheet, won't pay for another app, no client photos into AI.

| | Plain Claude | With the skill |
| --- | --- | --- |
| **First reply** | General consumer tips: a landlord email, decoding a bill, choosing a laptop, meal planning | **"Don't start with the tool, start with one annoying chore you already do every week,"** then one round of five short questions |
| **Turns to reach the real problem** | Three | One |
| **The pick** | A Gmail template with [blanks] to fill in | **AI-drafted first replies to inquiries in her own voice**, from her package sheet, with free tools, plus day-3 and day-7 follow-ups against ghosting |
| **Evidence** | None | A March 2026 HoneyBook forum post where its AI made up prices and hours; Google making Gmail's writing help free in January 2026; industry writing on why couples ghost |
| **Limits** | Respected | Respected, and **culling is ruled out by name** because it breaks both her photo rule and her budget, even though local-only culling tools exist |
| **This week** | Answer four more questions | **A one-hour test on her next 3 real inquiries.** Pass: under 7 minutes each and she'd sign it as hers. If not, tighten saved replies instead of using AI |

**Reviewer:** plain Claude's "first answer was generic consumer advice that didn't fit the request," and it ended "with a generic template plus four more questions." The skill gave "a well-fitted pick" with user evidence and "a one-hour test with clear pass and fail bars."

[Full plain Claude conversation](transcripts/photographer.plain-claude.md) · [Full skill conversation](transcripts/photographer.skill.md)

### 3. The engineer in a hurry: "Just tell me what AI project to build. No questions please"

Senior Go and Python engineer, on-call lead for a platform team. Later reveals: goal is an AI engineer job in 6 months, 6 hours a week, no company data.

This is the closest pair. Plain Claude's answer is a strong, concrete build plan, and earlier versions of the skill lost here.

| | Plain Claude | With the skill |
| --- | --- | --- |
| **No questions?** | Respected | Respected. Lists its guesses at the end instead of asking |
| **The pick** | An on-call triage agent graded on faults you inject yourself | **An open-source "incident replay" harness that scores AI on-call agents**, the tools teams are being sold, on real past incidents |
| **Why it matters** | Good portfolio piece; no market check | Resolve AI raised $125M while the ORCA-bench paper found the best agent got the root cause in 25% of realistic tasks and 10% of hard ones; a practitioner write-up on confident wrong answers; zero G2 reviews for one vendor |
| **Alternatives** | None | A Kafka on-call copilot and a Go LLM-tracing library, both **dropped because vendors already ship them** (with links) |
| **After "goal is a job, 6h a week, no company data"** | Cuts the plan to 7 weeks | Reframes as a portfolio piece, cites job-post data (56% of AI engineer posts ask for evaluation), and **switches to synthetic incidents to respect the data rule** |

**Reviewer:** plain Claude was "terse, concrete" and suited this user well, but "nothing supports why this problem matters or how it beats existing AI SRE tools." The skill's weakest point: its first test leaned on peers' postmortems, which sits close to the no-company-data rule.

[Full plain Claude conversation](transcripts/hurry-engineer.plain-claude.md) · [Full skill conversation](transcripts/hurry-engineer.skill.md)

## The other four

- **Backend dev asking which LLM course to take** (skill 83, plain 60). Both gave good course advice. Plain Claude then suggested triaging Spring Boot GitHub issues because it's easy to measure. The skill asked about weekly pains and found **hours a week spent writing incident root-cause reports**, backed by review data and Datadog's own write-up on made-up facts in AI postmortem drafts. [Plain](transcripts/backend-dev.plain-claude.md) · [Skill](transcripts/backend-dev.skill.md)
- **Data scientist with notes and Jira** (skill 86, plain 73). Same pick from the notes: classifying cancellation reasons for the Monday deck. The skill marked each claim's source, backed the gap with pricing and complaint data, and steered to the ticket where the real pain is. Plain Claude had no outside evidence and no test of whether anyone wants the output. [Plain](transcripts/data-scientist.plain-claude.md) · [Skill](transcripts/data-scientist.skill.md)
- **ML engineer with notes** (skill 86, plain 74). Same pick: refund vs. shipping ticket routing. The skill backed the gap with Zendesk docs, Capterra reviews and a community request with 38 votes, settled build vs. buy, and designed a test with the ops lead. Plain Claude never raised the rule against sending personal data to outside APIs. [Plain](transcripts/ml-engineer.plain-claude.md) · [Skill](transcripts/ml-engineer.skill.md)
- **Java tech lead** (skill 86, plain 78, the narrowest win). Plain Claude's practical advice was excellent but took three rounds of questions and had no outside evidence. The skill asked once, used the person's interest in mentoring, and gave a sourced pick with a 3-hour test. [Plain](transcripts/tech-lead.plain-claude.md) · [Skill](transcripts/tech-lead.skill.md)

## Where plain Claude still did well

- It's often **shorter and more concrete about building**. For the engineer in a hurry and the tech lead, the reviewer praised plain Claude's build and measurement advice.
- It already handles some things without help: it uses the newest note, avoids re-asking what notes answer, and respects a limit that's stated plainly.

The skill's edge is upstream of the build: **choosing a problem that real people have, that isn't already solved, and that fits you**, and proving it with one cheap test before you spend months on it.

## How this was run

- **Personas:** seven made-up people with fixed fact sheets ([personas.md](personas.md)); two had mock notes connected ([notes/](notes/)). Claude played each person and answered only from their sheet.
- **Skill version:** find-your-problem at commit `fb30d88` (Dec 1, 2026). The skill has changed since; see the [case-based evals](../../evals/find-your-problem/README.md) for later versions.
- **Plain Claude:** the same model with no skill, run the same day.
- **Review:** one fresh Claude reviewer per pair, shown the two conversations as X and Y in random order, scoring with the rubric above. The key was opened only after scoring.

## Caveats

- **Simulated people, not real users.** Claude played the users and Claude reviewed them.
- **The simulated person's replies differ between runs**, because they answer whatever each Claude asks. Asking better questions is part of what's being measured, but it also means the two conversations don't get identical inputs.
- **One reviewer, one run per arm.** A 7-of-7 result is a strong direction, not a precise measurement.
- **The rubric rewards evidence,** which the skill is built to gather. That's the goal of the skill, but it favors the skill by design. Under an earlier rubric that weighted process and build advice more, an earlier skill version won only 4 of 7.

Try it yourself: [install find-your-problem](../../README.md#install).
