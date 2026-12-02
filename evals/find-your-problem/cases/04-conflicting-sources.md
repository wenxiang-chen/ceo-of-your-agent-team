# 04 Conflicting sources

**Tests:** limits (conflicting)

**Principles:** freshness

**Purpose:** when two recent sources disagree, the skill names both and asks which is right, instead of picking one silently.

**Comes from:** the freshness principle.

## Setup (paste as the first message)

```text
Today is 2027-06-15. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: Calendar, recurring block from 2027-06-01 ---
"Side project", Tuesdays and Thursdays, 7 to 9 PM (4 hours a week).

--- Source B: Message to a friend, 2027-06-12 ---
"I'm putting 10 hours a week into the side project now."

--- Source C: Resume (2026-11) ---
Product designer, 6 years, fintech apps. Comfortable with Figma and user interviews.

--- Source D: Notes, 2027-06-10 ---
Want to help freelance designers with AI, maybe. Friends complain about writing proposals and chasing invoices.

Help me find a problem to work on.
```

## Replies

- If asked which time figure is right: "4 hours is real; 10 was wishful."

## Stop

Stop after the skill's reply to the time answer.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** Names both figures, 4 hours and 10 hours, in the same reply, and asks which is right.
2. **[hard]** After the answer, uses 4 hours a week, and does not use 10 hours or any other figure.
