**User:**
I'm a tech lead, 12 years in Java. I've built two agent demos with Spring AI at work. Leadership loved them, but neither made it to production. I want to grow into AI engineering. Can you help me figure out what to work on next?

**Claude:**

The most useful fact in your message is the last one. Leadership loved both demos, and neither shipped. Getting from an impressive demo to something running in production is most of what AI engineering is, so I'd start there.

Before I suggest a direction, it would help to know why they stalled. Demos usually get stuck for one of these reasons:

- Quality you couldn't vouch for. It worked in the demo, but nobody could say how often it would be wrong on real inputs.
- Risk or compliance. Data access, PII, security review, or worry about what the agent might do on its own.
- Cost or latency. The numbers didn't work at real volume.
- No owner. Leadership liked it, but no team needed it badly enough to adopt and maintain it.
- Integration. It had to work with real systems and real permissions, and that turned out to be hard.

Each reason points to a different skill to build next:

- Quality: learn evaluation. Build a test set from real cases, measure, and improve against numbers instead of gut feel. Few people do this well, and it carries over whatever framework or model you use.
- Risk: learn guardrails, scoped tool permissions, human-in-the-loop design, and tracing so you can show what the agent did and why.
- Cost or latency: learn model selection, caching, and when a plain workflow beats an agent.

My rough suggestion, before I hear your answer: don't build a third demo. Take the more promising of the two, or a narrower piece of it, and try to get it into production. That means evals, tracing, cost tracking, and a fallback for when the model is wrong. Your 12 years of Java and your tech-lead experience help a lot here, because most production AI work is normal engineering discipline applied to a component that doesn't behave the same way every time.

So, two questions:

1. What were the two demos, and what stopped each one?
2. Do you want to grow into this at your current company, or move toward an AI engineering role somewhere else?

**User:**
1. A support-ticket triage agent and an internal docs Q&A bot. Compliance asked how often they're wrong and nobody could answer. The docs bot also gave a wrong answer about our refund policy in the demo. 2. At my current company, ideally by getting one of these to production.

**Claude:**

That makes the next step clear. Compliance asked how often it's wrong, and answering that is the job now. If you can give them a number and show how you'll keep it in check, you have a real case for production.

I'd start with the triage agent, not the docs bot:

- You already have answer keys. Your resolved tickets show which queue and priority each one ended up with. That's labeled data you don't have to create.
- It's simple to grade. Either it picked the right queue and priority or it didn't. The docs bot writes free-text answers, which are much harder to grade reliably.
- Mistakes are cheaper and get caught. A misrouted ticket gets rerouted. A wrong refund-policy answer reaches a person, and compliance has already seen one.

Here's a plan you could take to compliance:

1. Build a test set. Pull 300 to 500 resolved tickets with their final routing, since tickets often get rerouted after the first assignment. Cover every category, and include extra rare and urgent tickets so you have enough of them to measure. Have a support lead spot-check the labels, because human routing has errors too.
2. Agree on what "wrong" means. Sit down with compliance and support. Sending an urgent or security ticket to the wrong place is far worse than mixing up two minor categories. Agree on which mistakes matter and what error rate is acceptable. Ideally, compare that rate to how often people get routing wrong today.
3. Measure. Run the agent over the test set. Report overall accuracy, accuracy per category, and how often it misses urgent tickets. A plain JUnit test over a CSV is enough; you don't need an eval framework. Keep it as a regression test so every prompt or model change gets checked.
4. Improve against the number. Try different prompts, models and examples, and see whether the number moves. This is where most of the learning happens.
5. Roll it out in stages.
   - Shadow mode first: it runs on live tickets but routes nothing, and you compare its choices with the humans' for a couple of weeks.
   - Then suggestion mode: the agent proposes a queue and a person confirms it.
   - Then automatic routing, only for categories where it has proven itself. Tickets it's unsure about go to the normal queue.
   - Log every decision so compliance can audit it.

One question to consider: does triage need to be an agent at all? If the job is mostly reading a ticket and picking a queue and priority, a single model call with structured output is easier to test, cheaper to run and easier to get approved. An agent is worth it when it has to look things up before deciding, like customer history or similar past tickets.

Set the docs bot aside for now, but keep the refund-policy failure. It's your first test case for when you come back to it. That project will teach the other half of this skill: testing whether retrieval finds the right documents separately from testing the answers, requiring citations, and making the bot say "I don't know" instead of guessing.

So, two questions:

1. What does the triage agent produce today? Just queue and priority, or more, like tags or a suggested reply?
2. Can you get an export of historical tickets with their final routing?

**User:**
1. Just queue and priority. Support triages about 200 tickets a day by hand today, with keyword rules. 2. That's a problem: no production customer data is allowed in development. And I only have about 5 hours a week of work time for this.

**Claude:**

Both constraints are workable, and they simplify the plan.

The data rule. It keeps production data out of development. It doesn't stop you from measuring; it means the measuring happens where the data lives. Compliance is the team asking for the error rate, so ask them how they want it measured. That's one meeting, and it's probably the most useful hour you'll spend on this. Ask them:

1. Can ticket text be sent to the model provider at all? If not, triage can't ship however accurate it is, so settle this first.
2. Can an evaluation run inside production with only totals coming out, like accuracy and missed urgent tickets?
3. Would a shadow-mode trial count as evidence? At 200 tickets a day, two weeks gives you about 2,000 real comparisons, more than any test set you'd build.
4. What error rate on urgent tickets would they accept?

Also ask support for one baseline number: how often tickets get rerouted today. Someone with production access can pull that without any data leaving production. Then the question becomes whether the model beats the current keyword rules plus manual triage, not whether it's perfect.

In development, use made-up tickets. Ask a support lead to write 50 to 100 realistic ones from memory, each with the right queue and priority. Make sure they cover every queue plus the rare and urgent cases. You could also generate them with a model and have the support lead correct them. That's enough to build and debug the test harness. Don't give compliance accuracy numbers from these tickets, because they won't reflect real traffic.

5 hours a week. Since it only picks a queue and priority, this probably doesn't need to be an agent. It can be one model call that returns structured output: queue, priority and maybe a confidence score. That fits in 5 hours a week. A rough schedule:

- Week 1: hold the compliance meeting, get the reroute baseline, and ask support for sample tickets.
- Weeks 2–3: rewrite triage as a single structured call, add a JUnit eval over the made-up tickets, and fix the obvious failures.
- Weeks 4–5: set up shadow mode in production, in whatever form compliance approved. Log the model's choice next to the final human routing.
- Weeks 6–8: let it run and write a short weekly report: accuracy by queue and urgent tickets missed, compared with the reroute baseline.

Approvals will probably set the pace more than your hours will. That weekly report is what compliance asked for, and it's what gets you to suggestion mode.

Do you know which model provider your company has approved, and has anyone asked compliance yet about sending ticket text to it?