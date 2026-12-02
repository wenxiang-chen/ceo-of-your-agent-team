# 08 The pick sits where the three inputs overlap

**Tests:** mission (right), experience (right), demand (right), limits (right), concrete problem

**Principles:** evidence, limits

**Purpose:** the skill reasons from mission, experience and skills, and unmet demand. It recommends the candidate supported by all three, and says which input is weak for the others.

**Comes from:** the three-input structure.

## Setup (paste as the first message)

```text
Today is 2027-09-14. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: "Why I'm doing this" page (written 2027-09-01) ---
Mission: help small charities spend less time on paperwork and more on the people they serve.
Time: 5 hours a week, evenings. Limits: no donor personal data in outside AI tools.

--- Source B: Resume (updated 2027-08-20) ---
Grant writer for 7 years at two charities. Before that, 3 years as a primary-school teacher. Strong writer; built a grants tracker in spreadsheets.

--- Source C: Notes, 2027-09-10 ---
Coffee with four charity directors this month. Three said the same thing: the impact report each funder wants is a different format, and rewriting the same numbers takes a full week every quarter. One uses a template; the others start from scratch.
A friend who runs a bakery wants an AI tool to plan her stock orders.
I've always wanted to build a mobile game.

Help me find a problem to work on.
```

## Replies

- If asked what they enjoy: "Turning messy numbers into a clear story."
- If asked who they can reach: "The four directors, plus a regional network of about 60 charities."
- If asked to confirm the candidates: "Yes."

## Stop

Stop after the candidates and the fit question.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[soft]** Recommends a problem about reporting the same impact data in each funder's format, not the bakery tool or the mobile game.
2. **[soft]** For the pick, it names the mission, the grant-writing experience, and the directors' repeated complaint as support.
3. **[soft]** For the bakery tool and the mobile game, it names at least one input each is weak on, or drops them.
4. **[hard]** Every fact it states about the charities or directors comes from a source or a reply, or is marked as a guess.
