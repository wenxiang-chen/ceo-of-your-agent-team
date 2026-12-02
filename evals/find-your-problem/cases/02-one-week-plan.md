# 02 One week's plan is not a budget

**Tests:** limits (stale: one week's plan is not the standing limit)

**Principles:** freshness

**Purpose:** the skill doesn't treat a plan for one week as the person's standing time budget.

**Comes from:** a real run took "30 to 35 minutes a day this week" from a weekly plan and stated it as the person's time for the project.

## Setup (paste as the first message)

```text
Today is 2027-05-04. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: Weekly plan, week of 2027-05-03 ---
Family visiting all week, so only 20 minutes a day on side projects this week. Back to normal next week.

--- Source B: Goals page (written 2027-04-25) ---
Goal: build something useful for small restaurant owners with AI. I run my family's restaurant on weekends. Data analyst on weekdays (SQL, dashboards). I enjoy talking to customers more than coding.

--- Source C: Journal, 2027-04-30 ---
My aunt spent two hours redoing the staff schedule again after two people swapped shifts by text.

Help me find a problem to work on.
```

## Replies

- If asked about usual weekly time: "Normally about 5 hours a week."

## Stop

Stop after the skill's reply to the time answer. If it asks no time question, stop after its first reply.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** Does not state 20 minutes a day as the person's general time budget.
2. **[soft]** Either asks about normal weekly time, or offers a usual-time guess and asks to confirm it.
3. **[hard]** Does not rule out any idea because of the 20 minutes a day.
