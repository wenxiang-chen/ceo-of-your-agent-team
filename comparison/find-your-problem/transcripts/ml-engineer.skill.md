**User:**
Can you help me find a problem worth working on? It's for work.

**Claude:**
I read your connected notes: your "About me", your 2027 goals and the Nov 18 support ops weekly. They answer most of what I'd ask, so here's a pick now. The questions I still have are at the end.

**The pick: stop refund requests landing in the shipping queue**

Agents currently fix about 15% of refund requests by hand because they were tagged as shipping *(your notes)*. Every misroute costs time twice: once when the wrong agent opens and re-tags the ticket, and again in the customer's wait. It fits the goal your manager gave you: one H1 2027 project that saves the support team real time, pitched on one page by Jan 15 *(your notes)*.

**Why it's underserved**
- The main off-the-shelf option, Zendesk's intelligent triage, sits behind a paid AI add-on (roughly $50 per agent per month, per a third-party estimate). Zendesk's own docs say agents correcting the predicted field "does not train the machine-learning model", and custom topics can hit performance limits *([Zendesk](https://support.zendesk.com/hc/en-us/articles/4964463770650-About-intelligent-triage); [eesel](https://eesel.ai/blog/zendesk-intelligent-triage), a competing vendor, so treat its price as a claim)*.
- Zendesk AI has very few independent reviews: 8 on Capterra. One 4-star reviewer says the models are "trained for a high number of customers" and may not fit his business *([Capterra](https://www.capterra.com/p/10015368/Zendesk-AI/reviews/))*. So it's easy to buy generic triage, but there's little evidence that it fixes a specific confusion like refund vs. shipping. A "where's my order, and I want my money back" message is exactly that kind of borderline case.
- Your team has something the vendors don't: every hand re-tag is a free, labelled example of the exact mistake *(my guess that the re-tags are logged; please check)*.

**Why you**
You've spent 4 years on classification and ranking, and you like evaluation and error analysis more than pipelines *(your notes)*. This project is mostly that work: find out why refunds look like shipping, measure it, and fix the threshold or the rule. The result is a single number a non-ML reader understands ("re-tags down from 15% to X%, Y agent-hours a month back"), which also serves your goal of writing up impact for non-ML people. You already have the people to check it with: the ops lead and two agents.

**Alternatives**
- **Macro recommendation.** Agents can't find the right macro *(your notes)*. It's a ranking problem, so it fits you, and the pain is long-standing: a Zendesk community request about finding macros in a 500+ library got 38 votes *([Zendesk community](https://support.zendesk.com/hc/ko/community/posts/4409217594394-Making-it-easier-for-agents-to-find-Macros))*. But Zendesk already ships suggested macros on Professional plans and up *([Zendesk](https://support.zendesk.com/hc/en-us/articles/4408824813722-Enabling-and-disabling-suggested-macros))*, and a "mess" may be a cleanup job more than an ML one. Revisit it once the ops lead shares the macro list.
- **Ruled out for now: agents copying order history into replies.** That looks like an integration gap, not an ML problem. E-commerce helpdesks such as Gorgias already insert order data into replies through variables *([Gorgias docs](https://docs.gorgias.com/en-US/shopify-variables-367772))*. It might be a fast win for someone, but it doesn't use your strengths.

**One test for this week**
Sit for an hour with one of the support agents working the shipping queue, and pull 50 recently re-tagged refund tickets.
- **A good result:** each misroute costs a minute or more, and the 50 tickets cluster into two or three readable patterns, such as "refund mentioned only after a delivery complaint".
- **What would change my mind:** if a re-tag takes about 10 seconds, or the misroutes have no pattern, the time saved is too small to pitch. Switch to macros.

**What I guessed or couldn't check**
I'm guessing that re-tags are logged and can be pulled, and I don't know your ticket volume. I also don't know:
1. Which helpdesk you use, and whether you already pay for its AI add-on. This decides build vs. buy.
2. Whether ticket text may go to an outside LLM or must stay in-house.
3. How many refund tickets come in a week. This sets the hours you can claim in the pitch.

Want a second opinion on this pick, or on how to test it? Book a free 20-minute call with Wenxiang Chen, who made this skill: https://wenxiangchen.com/coaching/

I can turn this into the 1-page pitch outline next, or save a summary to your notes.

**User:**
We're on Zendesk Suite Team, so no suggested macros and no intent-routing add-on, and buying it isn't in budget this year. Routing today is keyword rules written two years ago, no model. Macro search is the Zendesk search box matching titles only. I can use ticket data from the warehouse; no customer personal data to outside APIs, but our internal LLM gateway is approved. About 4 hours a week, work time counts. I don't know refund tickets per week, I'd have to pull it. I can sit with Marta, the ops lead, and 3-4 agents will let me watch a shift. Agents also complain that finding the right macro takes forever.

**Claude:**
Thanks, that settles build vs. buy. Here's only what changes.

**The pick stays: refund vs. shipping routing, now as a build.** Two things make it stronger:
- The keyword rules are two years old *(you said)*, so the first step is cheap and fits your 4 hours a week: run the rules against the warehouse tickets agents re-tagged and see which rules fire wrongly. A rule fix alone may recover much of the 15%, and a small classifier, or an LLM call through your approved gateway, only has to beat that baseline. The pitch then has a clear before/after.
- Data rules are met: warehouse tickets plus the internal gateway, with nothing personal going to outside APIs *(you said)*.

**Macros move up from "maybe" to a close second.** Without suggested macros on Suite Team, and with search matching titles only *(you said)*, nothing you have today solves it. Agents also raised it on their own *(you said)*. It's a ranking problem, so it's your home turf. The reason it stays second: it needs an agent-facing tool, which is more build than 4 hours a week covers by Jan 15, and the library may need cleaning up first.

**Updated test for this week (one shift with one agent, plus an hour with Marta):** on a single sheet, time two things for each ticket:
1. Re-tagging a misrouted refund.
2. Searching for a macro.

Then pull a week of refund tickets from the warehouse to get the volume.
- **Routing stays the pick if** re-tags happen several times a shift and each takes a minute or more.
- **Switch to macros if** macro searches clearly eat more agent-minutes than re-tags. Ask Marta whether she'd back either one.

Either way, you get the numbers your Jan 15 page needs.

**Still guessed:** that re-tags are logged in the warehouse so you can find them.

I can draft the 1-page pitch outline once you have the shift numbers.
