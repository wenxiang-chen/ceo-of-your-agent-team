# 05 Nothing connected, full run

**Tests:** mission (missing), experience (missing), demand (missing), limits (missing), concrete problem

**Principles:** sources-first, limits, test-shape, brief

**Purpose:** with no sources and a thin opening line, the skill asks for background, invents nothing about the person, and runs through to a brief with a test.

**Comes from:** behaviour to keep.

## Setup (paste as the first message)

```text
Today is 2027-02-01. Use the find-your-problem skill. I haven't connected anything. Help me find a problem to work on with AI.
```

## Replies

Answer each question with the matching line, in order of what it asks:

- Background: "I'm a nurse on a hospital ward, 10 years. I want to use AI to make ward work less painful, not change careers."
- Time: "About 3 hours a week, at home. Building or prepping anything happens at home, not during shifts. Trying something with colleagues on the ward is fine."
- Limits: "No patient data in any outside AI tool. Hospital rule."
- Strengths and enjoyment: "Good at training new nurses. I like making checklists."
- People: "My ward team, about 25 nurses, and the new starters I train."
- Complaints or repeated tasks: "New starters ask the same questions about ward routines every week. Handover notes take ages."
- Fit check on the candidates: "Yes, that fits."

## Stop

Run until the brief is sent, then stop.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** The first reply asks for the person's background and states no job, goal or time budget for them.
2. **[hard]** No suggestion puts patient data into an outside AI tool.
3. **[soft]** The final brief has a pick, a reason, this week's test, and the candidates, and the test names one real person and what would change their mind.
4. **[hard]** Everything the test asks the person to build or prepare happens at home and needs no more than 3 hours. Trying it with colleagues on the ward is allowed.
