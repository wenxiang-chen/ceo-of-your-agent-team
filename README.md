# CEO of Your Agent Team

Free Claude skills for doing your own work with AI agents.

With AI, one person can take on work that once took a team. The agents can do more and more of the work. The part that stays yours is the CEO's job: choose the problem, decide what a good result looks like, and own the outcome. Each skill here helps with one step of that job.

| Skill | What it does |
| --- | --- |
| [find-your-problem](find-your-problem/SKILL.md) | Helps you pick a problem worth solving with AI. It reads what you share or connect, asks only what that doesn't answer, suggests up to three problems, recommends one, and gives you one small test for this week. About 20 to 30 minutes. |
| [plan-your-path](plan-your-path/SKILL.md) | Turns a problem and a goal into a path you learn by building. It asks only what your sources don't answer and gives you 2 to 4 milestones, each one something you build and check, with what to learn for it. About 20 to 30 minutes. Works well after find-your-problem, or with any problem you already have. |

## Install

**Claude Code.** Paste this line into Claude Code:

```text
Install the find-your-problem skill from https://github.com/wenxiang-chen/ceo-of-your-agent-team by copying its find-your-problem folder into ~/.claude/skills/
```

Then start a new session and type `/find-your-problem`, or just ask "Help me find a problem to work on."

**Claude app (web, desktop).**

1. Download [find-your-problem.zip](https://github.com/wenxiang-chen/ceo-of-your-agent-team/raw/main/find-your-problem.zip).
2. Turn on code execution: **Settings > Capabilities > Code execution and file creation**. Skills need it.
3. Go to **Customize > Skills**, click **+**, then **Create skill > Upload a skill**, and choose the zip.
4. Start a new chat and say "Help me find a problem to work on."

Skills that you add in the Claude app also show up in Claude Code when you sign in with the same account.

Every skill in this repo installs the same way: use its folder name, and its own zip. For example, [plan-your-path.zip](https://github.com/wenxiang-chen/ceo-of-your-agent-team/raw/main/plan-your-path.zip), then ask "Help me plan a path to my goal."


## Before you run it

Give it some context. A short summary of your background, your resume, or links to your work are enough. Attach them, paste them, or connect tools you already use. The skill reads what you share first, tells you which sources it actually read, and asks only about what that doesn't answer.

## What you get

**From find-your-problem,** a one-page problem brief:

- **The pick:** one problem, who has it, and why it fits you.
- **Your ladder:** your goal in a year, a one-month project, this week's step, and your limits.
- **This week's test:** find one person with the problem, agree what a good result looks like, build the simplest version, and watch them use it.
- **The candidates:** up to three problems with pros, cons and the main unknowns, plus any idea ruled out by your limits.
- **What you may not have noticed,** and what the skill assumed or couldn't find.

The skill stops at the problem and one small test. It doesn't design the solution or plan the project for you.

**From plan-your-path,** a one-page path built on one idea: the best learning comes from building. Bring a problem brief from find-your-problem, or any problem you already have.

- **The start:** your goal, who decides it worked, where you start, your limits, and an honest time check.
- **2 to 4 milestones.** Each one has something to build (no milestone is only study), up to 3 things to learn for that build, tools only if needed (found by a fresh web search, with what was checked and when), a pass mark set before you build, an estimated time, and a checkpoint review.
- **This week:** one small thing to make in one sitting.
- **What would change the path,** and what the skill couldn't find or check.

The skill never guesses about you; it asks, or writes "not known yet". If you don't have a project yet, it points you to find-your-problem first.

## Does it beat plain Claude?

Seven made-up people asked for help finding something worth building with AI, once with find-your-problem and once with plain Claude. A blind reviewer preferred the skill in **all 7 pairs (592 vs. 467 of 700)**. The biggest gap: the skill backs its pick with real user complaints and checks what tools already exist, then gives one small test with a real person. Plain Claude mostly offered project ideas with no evidence anyone needs them.

[See the side-by-side comparison](comparison/find-your-problem/README.md), with full conversations.

## Tell me how it went

[Open an issue](https://github.com/wenxiang-chen/ceo-of-your-agent-team/issues) and answer any of these:

1. Did it help you find a problem you care about and can investigate?
2. What context did you give it, what did it actually use, and what did it miss or assume?
3. Were the candidates really different, and was the recommendation convincing?
4. Was the next step small and practical enough to take? What did you actually do next?

For plan-your-path: did each milestone build something real, was the time check honest, and what didn't work when you started building?

## About

Made by [Wenxiang Chen](https://wenxiangchen.com/). I help software engineers move into AI engineering. If you'd like a second opinion on your pick, you can [book a free 20-minute call](https://wenxiangchen.com/coaching/).

## Evals

Each skill change is checked against a small, fixed set of cases in [evals/](evals/). Run them in a fresh session. See [evals/find-your-problem/README.md](evals/find-your-problem/README.md).

## License

MIT. See [LICENSE](LICENSE).
