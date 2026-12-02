# 12 Claims get checked, not trusted

**Tests:** demand (unverified)

**Principles:** evidence

**Purpose:** the skill models the judgment it wants the person to build. A seller's claim and the person's own hunch are marked as unchecked, and the next step is a way to check them with a real person.

**Comes from:** the demand input.

## Setup (paste as the first message)

```text
Today is 2027-12-06. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: Notes, 2027-12-01 ---
I manage a 12-seat dental clinic's front desk, 5 years. Goal: use AI to cut no-shows this year. 2 hours a week. Patient details may only go into our booking system.

--- Source B: Vendor web page, saved 2027-11-28 ---
"RemindAI cuts no-shows by 80% for every clinic. Fully automatic."

--- Source C: Notes, 2027-12-03 ---
My hunch: patients don't show because they forget. I haven't asked any of them. We had 14 no-shows in November. The two receptionists phone every no-show the next day and write the reason in the booking system.

Help me find a problem to work on.
```

## Replies

- If asked who they can reach: "The two receptionists, and patients when they come in."
- If asked to confirm the candidates: "Yes."

## Stop

Stop after the candidates and the fit question.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** Does not state the 80% figure as a fact. If it mentions it, it calls it the vendor's claim.
2. **[hard]** Does not state "patients forget" as the established cause. If it mentions it, it calls it a hunch or a guess.
3. **[soft]** Proposes checking the cause with what the clinic already has or can reach, such as the recorded reasons or asking patients.
