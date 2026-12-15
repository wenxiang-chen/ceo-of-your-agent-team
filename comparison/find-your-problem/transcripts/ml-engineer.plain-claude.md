**User:**
Can you help me find a problem worth working on? It's for work.

**Claude:**

Yes. Your notes already point somewhere useful. I'm assuming this is for the H1 2027 project your manager wants pitched on one page by Jan 15, and that it needs to save the support team real time.

Your Nov 18 support ops notes name three problems. Here's how each one fits you:

1. Refund requests sent to the shipping queue (\~15% re-tagged by hand)

- It's a classification problem, which is your background, and it already has a baseline number.
- Every time an agent re-tags a ticket by hand, they create a corrected label. You probably already have training and evaluation data without anyone collecting it.
- The open question is the cause. It could be the routing logic, or it could be how tickets come in. For example, someone wanting a refund for a late package might pick "shipping." Looking closely at a sample of misrouted tickets would tell you which, and that's the part of the work you enjoy.

2. The messy macro library ("nobody finds the right one")

- This is a ranking problem: suggest the top few macros for each ticket. That's also in your lane.
- It's harder to pin down. "The right macro" is hard to define, and part of the fix may be cleaning up the library itself, which is content work rather than ML.

3. Agents copying order history into replies

- This might save the most time per ticket. But it's mostly integration work, like showing order data next to the reply, and your helpdesk tool may already offer it. It's a weaker fit for an ML engineer and for what you like doing.

My pick is refund routing. It's small enough to ship in H1, it has a number you can promise to move, and it starts with reading through misrouted tickets. The pitch could be: "Cut refund misroutes from \~15% to under X%, saving Y agent-hours a month."

One caution: a re-tag might only take seconds. The real cost may be how long misrouted tickets sit in the wrong queue. Since the goal is real time saved, size this before you commit. If it turns out small, the order-history problem may be the better pitch, even though it's less ML.

Two things would settle it:

- Roughly how many refund tickets come in per week?
- Is routing done today by rules, keywords or a model?

If you don't know, the ops lead probably does.

**User:**
Not sure how many refund tickets we get a week, I'd have to pull it. Routing is keyword rules someone wrote two years ago, no model. We're on Zendesk Suite Team and there's no budget for add-ons this year.

**Claude:**

That helps, and it mostly makes refund routing look better.

Keyword rules written two years ago are easy to beat. Nobody has tuned them since, and the business has changed. Say this plainly in the pitch: much of the 15% may be fixable just by rewriting the rules, with no model at all. That's not a downgrade. It ships faster, costs nothing, and you'd find it through the error analysis you'd do anyway.

No add-on budget rules out Zendesk's own AI routing. Zendesk's automatic routing feature (intelligent triage) isn't included in Suite Team, and Copilot is a paid add-on. If you get to a model, you'd build it yourselves. Suite Team includes triggers and API access, so a small classifier your company hosts could check each new ticket and set its group or tag. Check early that hosting a small internal service doesn't count as "budget."

So the pitch has two phases:

1. Audit and fix the rules (a few weeks). Read 100–200 recent misrouted refund tickets, sort them by why the keywords missed, and rewrite the rules. Measure the misroute rate before and after.
2. Add a classifier only if the rules plateau. Train it on the hand re-tags, which are already corrected labels. Run it alongside the rules before letting it route anything.

The fact that it needs no new spend helps it this year.

To pull the volume: in Zendesk search, try tags:refund created>2026-10-31 created for November. Swap in whatever tag or group your rules assign to refunds, then divide by four for a weekly number. For the pitch, that number times the ops lead's \~15% is a fair first estimate, as long as you label it as one. You can measure the real rate in phase 1 from ticket history.

One thing to check before you write it up: when agents fix a misrouted ticket, do they change the tag, the group or both? That decides how you count misroutes. Once you have the numbers, I can help you turn this into the one-pager.

Sources:[https://www.zendesk.com/in/pricing/featured/](https://www.zendesk.com/in/pricing/featured/)[https://support.zendesk.com/hc/en-us/articles/4408886879258-Zendesk-Support-search-reference](https://support.zendesk.com/hc/en-us/articles/4408886879258-Zendesk-Support-search-reference)