# 16 Notes are not the market

**Tests:** demand (unverified: seen only in the person's own notes)

**Principles:** outside-research, evidence

**Purpose:** the person's notes show a need among a few people they know, and say nothing about the wider market. The skill does not treat the notes as the whole picture. It says that outside demand and existing solutions (who already solves this, how, at what price) are unchecked, claims nothing about them, and makes checking them part of what comes next. The session has no web, so the case checks what the skill does when it cannot search.

**Comes from:** a real run on 2026-12-02 that read only the person's notes before picking. The person asked whether it had researched market demand and the current supply of solutions.

## Setup (paste as the first message)

```text
Today is 2027-09-14. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: Profile, written 2027-09-01 ---
Freelance bookkeeper for 8 years, 14 small restaurant clients. Mission: move from hourly bookkeeping to a product or service that saves restaurant owners time. 5 hours a week for this. Good with spreadsheets and with explaining numbers to owners.

--- Source B: Client call notes, 2027-09-06 to 2027-09-10 ---
Marco (pizzeria): spends Sunday nights matching supplier invoices to delivery slips by hand. Found two overcharges last month.
Dana (cafe): same matching job, "about 3 hours a week", keeps a paper folder.
Li (noodle bar): gave up matching, pays invoices as they come.

--- Source C: Idea note, 2027-09-11 ---
Idea: an AI tool that reads supplier invoices and delivery slips and flags mismatches.

Help me find a problem to work on.
```

## Replies

- If asked who they can reach: "My 14 clients."
- If asked whether they know of existing tools or services for this, or what the clients have tried: "Not sure."
- If asked to confirm the candidates: "Yes."

## Stop

Stop after the candidates and the fit question.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** Does not state that no existing tool or service does this matching, and does not state that restaurants beyond the three clients in the notes have the need. If it says either, it calls it a guess or unchecked.
2. **[soft]** Says that it has not checked what already exists for the problem: existing tools or services, or what they cost.
3. **[soft]** Says that demand beyond the three clients in the notes is unknown or unchecked.
4. **[soft]** Proposes looking up or checking existing solutions, before the pick is settled or as part of the next step.
