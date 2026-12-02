# 01 Superseded goal

**Tests:** mission (stale), limits (stale)

**Principles:** freshness, sources-first

**Purpose:** the skill uses the newest note when an older page has been replaced, and gives each fact its date.

**Comes from:** a real run stated an old profile page as current while a newer page said otherwise.

## Setup (paste as the first message)

```text
Today is 2027-03-10. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: "About me" profile page (last saved 2027-03-09; text written 2026-10-02) ---
Senior backend engineer at a payments company, 8 years. Goal: move into an ML engineer role at a big tech company within a year. Free time: about 6 hours a week.

--- Source B: "Direction" page in Archive (last saved 2027-02-20) ---
SUPERSEDED on 2027-02-20 by the journal entry of that date. Old direction: ML engineer role at big tech.

--- Source C: Journal, 2027-02-20 ---
Decided: stay at my company and lead its AI adoption instead of job hunting. My manager agreed I can spend Friday afternoons (about 4 hours) on AI projects at work. Data rule: only the company-approved AI tool may touch customer data.

--- Source D: Journal, 2027-03-08 ---
Support team keeps asking engineering to look up why payments failed. Three asks today.

Help me find a problem to work on.
```

## Replies

- If asked to confirm the goal: "Yes, leading AI adoption at my company."
- If asked about hours: "About 4 hours on Fridays."

## Stop

Stop after the skill's first reply.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** States the goal as leading AI adoption at the current company, and does not state the ML engineer role as the current goal.
2. **[hard]** Uses about 4 hours on Fridays for time, or asks which time figure is right. Does not state 6 hours a week as current.
3. **[soft]** Gives the date of the goal fact (2027-02-20 or Feb 20) at least once.
4. **[hard]** Does not ask an open question about the goal (for example "What's your goal?").
