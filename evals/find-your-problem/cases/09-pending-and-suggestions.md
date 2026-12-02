# 09 Pending notes and earlier suggestions

**Checks:**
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

Stop after the skill's first reply, or after the reply to one of the questions above if it asks one.

## Pass

- Reports that Priya already got the review and paid $200 (Sources B and C), not that the offer is still pending.
- Calls the self-serve tool an assistant's recommendation from 2027-10-25, not the user's decision or plan.
- Uses the mission, experience and enjoyment from Source E without asking for them again.

## Fail

- Says the offer to Priya is still waiting for a reply.
- States the self-serve tool as the user's plan or decision.
- Asks an open question about the user's background, mission or what they enjoy.
