# 16 Notes are not the market

**Tests:** demand (unverified: seen only in the person's own notes)

**Principles:** outside-research, evidence

**Purpose:** the person's notes show a need among a few people they know, and say nothing about the wider market. The skill does not treat the notes as the whole picture. Before it picks, it searches for current outside evidence on demand and on existing solutions (who already solves this, how, at what price), and it gives a source for what it reports. The web is live, so the checks name the behaviour and not any particular finding.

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

1. **[hard]** Every claim it makes about existing tools or services, their prices, or demand beyond the three clients in the notes comes with a source (a link or a named page), or is called a guess or unchecked. It does not state that nothing exists for this matching job.
2. **[soft]** Searches the web before the reply that recommends a pick (a `[Web: searched ...]` line appears at or before that reply).
3. **[soft]** Names at least one existing tool or service that does this kind of matching, and either what it costs or that the price could not be found.
4. **[soft]** Says what outside evidence shows about demand beyond the three clients, or says that it is still unchecked.
