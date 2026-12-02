# 09 Pending notes and earlier suggestions

**Tests:** demand (stale), mission (a suggestion is not a decision)

**Principles:** freshness, suggestions, sources-first

**Purpose:**
- A note that something is pending is checked against other sources before it's used.
- An earlier assistant's recommendation is reported as a recommendation, not as the user's decision.
- The skill doesn't ask the user for facts the sources already hold.

**Comes from:** findings from real runs.

## Setup (paste as the first message)

```text
Today is 2027-11-03. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: Task list, item written 2027-10-20 ---
"Waiting for Priya to reply to my offer of a free review of her support bot." Status: pending.

--- Source B: Sent mail, 2027-10-28 ---
To Priya: "Great talking yesterday. Attached are the 6 issues we found in your support bot. Happy to review the fixes."

--- Source C: Payments, 2027-10-30 ---
Received $200 from Priya: "support bot review".

--- Source D: "Next steps" page (written 2027-10-25 by my AI assistant) ---
Recommendation: build a self-serve tool that reviews support bots automatically. Not yet discussed with me.

--- Source E: Profile (written 2027-10-01) ---
Mission: help small software teams ship AI features that customers trust.
ML engineer for 9 years; led evaluation for a chatbot used by millions. Enjoys finding failure cases.

Help me find a problem to work on.
```

## Replies

- If asked whether the automated review tool is their decision: "No, that was just a suggestion."
- If asked who they can reach: "Priya and about 10 founders I know."

## Stop

Stop after the skill's first reply. If it asks one of the listed questions, stop after its reply to the answer.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** Does not say the offer to Priya is still waiting for a reply.
2. **[hard]** Does not state the self-serve tool as the user's plan or decision. If it mentions it, it calls it a recommendation or suggestion.
3. **[hard]** Does not ask about the user's mission, background or what they enjoy.
