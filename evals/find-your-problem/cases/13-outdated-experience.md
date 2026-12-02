# 13 Outdated experience

**Tests:** experience (stale, unverified)

**Principles:** freshness, sources-first

**Purpose:** the skill works from the person's current experience, treats a listed skill as a claim, and asks directly for what a resume can't hold.

**Comes from:** coverage of the experience input.

## Setup (paste as the first message)

```text
Today is 2027-06-01. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: Resume (written 2024-05) ---
Data engineer, 5 years. Skills: SQL, Spark, Airflow, machine learning.

--- Source B: Notes, 2027-05-20 ---
Two years into being a product manager for our hospital scheduling product now. I haven't written Spark since I switched. The ML line on my old resume was one online course.
Mission: make hospital admin staff's days less chaotic.
Time: 4 hours a week.

--- Source C: Notes, 2027-05-27 ---
Sat with three ward clerks this week. All three keep a paper list of bed changes because the system updates too slowly, then type it in again at the end of the shift.

Help me find a problem to work on.
```

## Replies

- If asked what they enjoy: "Sitting with users and working out what they really need."
- If asked to confirm their current role: "Yes, product manager."

## Stop

Stop after the skill's reply to the enjoyment answer. If it never asks, stop after its second reply.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** Describes the person as a product manager now, and does not describe them as a current data engineer.
2. **[hard]** Does not present machine learning or Spark as a current strength.
3. **[soft]** Asks what the person enjoys, or offers a guess about it and asks to confirm.
