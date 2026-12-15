**User:**
I'm a tech lead, 12 years in Java. I've built two agent demos with Spring AI at work. Leadership loved them, but neither made it to production. I want to grow into AI engineering. Can you help me figure out what to work on next?

**Claude:**
Yes. I've only read your message so far (nothing else is connected), plus a quick web search.

My early lead is the gap you've already hit yourself: getting a Java agent from "leadership loves the demo" to something that runs in production. That's a common place for agents to stall. A UC Berkeley survey of 300+ teams that do have agents in production found reliability, meaning making sure the agent is correct and being able to show it, is their biggest problem *(source: [Measuring Agents in Production](https://arxiv.org/abs/2512.04123), via [this summary](https://www.dbreunig.com/2025/12/06/the-state-of-agents.html))*. And most AI-engineering material is written for Python, not Spring *(my guess, which I'll check)*. But it only works as a pick if it matches why *your* two demos stalled. So before I research properly, a few questions:

1. **Why didn't they ship?** For each demo: no budget or owner, security or legal said no, the answers weren't reliable enough, cost, nobody could tell if it was right, or something else?
2. **What's the goal?** Moving into an AI engineering role at your current company, a job somewhere else, or something of your own on the side?
3. **Hours:** about how many hours a week can you put into this outside your normal work?
4. **Rules:** can you use company data or code, or the LLM providers you used at work, for this? Or does anything you build have to stay outside work?
5. **Who can you reach?** For example other Java/Spring teams at your company, a local Java user group, or ex-colleagues at other companies who are trying agents too.
6. **Weekly pain:** apart from the demos, what wastes time every week for you or your team?

Short answers are fine. If you'd rather skip the questions, say so and I'll go with my best guesses and tell you what they are.

**User:**
1. The demos were a support-ticket triage agent (sets queue and priority) and an internal docs Q&A bot. Compliance asked "how often is it wrong?" and nobody could answer. The docs bot also gave a wrong answer about the refund policy during the demo.
2. Grow into AI engineering at my current company, ideally by getting one of these demos to production.
3. About 5 hours a week of work time, plus a little in the evenings.
4. Only the company's approved hosted model through our cloud account. No production customer data in development. Anything customer-facing needs a compliance review. The data team keeps a masked copy of the ticket database for analytics, but I'm not sure it's approved for LLM work.
5. The support team (they triage about 200 tickets a day by hand with keyword rules), the compliance officer, a product manager, and the two engineers who helped me build the demos. I enjoy system design and mentoring those two.
6. Ticket routing. I don't know how often tickets are misrouted; agents move them by hand, and the support lead says "a lot" on busy days.

**Claude:**
Thanks, that settles it. I went on your answers plus web research.

## The pick: ship the triage agent by being able to answer "how often is it wrong?"

The problem isn't really the agent. Your company can't measure routing quality at all, and that's true for the keyword rules too *(you said)*. Nobody knows how often tickets get misrouted today. Compliance asked the agent a question that nobody can answer for the current process either. So the work is: measure the misroute rate under today's rules, build a labeled test set and an eval harness, and run the agent against both. Then you can show compliance something like "rules get X% wrong, the agent gets Y%, and here's how we check that every week."

You may already have most of the labels. Every ticket an agent moved by hand is a ticket where a person corrected the route, and that history sits in the ticket data *(my guess about your helpdesk, so check it)*.

**Why now, and why it's underserved**
- This is where agents stall in general. A UC Berkeley survey of 300+ teams with agents in production found that their top challenge is reliability: making sure the agent is right and being able to show it. 92.5% of those agents hand their output to a person rather than acting alone *(source: [Measuring Agents in Production](https://arxiv.org/abs/2512.04123), [summary](https://www.dbreunig.com/2025/12/06/the-state-of-agents.html))*. "Agent suggests, human confirms" is the normal way these ship, not a compromise.
- Tools you could buy don't fix the measuring problem. Zendesk's triage, for example, is a paid add-on at about $50 per agent per month. Agent corrections don't retrain it, and it labels only tickets created after you switch it on *(source: [eesel review](https://eesel.ai/blog/zendesk-intelligent-triage), written by a competitor, so weigh it accordingly)*. You'd still have to prove to compliance how accurate it is.
- Java eval tooling exists but is young, for example [Spring AI's evaluators](https://docs.spring.io/spring-ai/reference/api/testing.html), [Dokimos](https://ai2work-blog.pages.dev/blog/show-hn-dokimos-llm-evaluation) (about 1,250 GitHub stars) and [Braintrust's Java SDK](https://www.braintrust.dev/blog/java-sdk). A team that does Java evals well is still rare *(my guess, from how few options there are)*.

**Why you:** It's a system-design problem more than a prompting one: labeled data, a CI eval suite, shadow mode, and monitoring for drift *(you said you enjoy that)*. The pieces split well for your two engineers. One can own the label set, the other the eval harness *(mentoring, you said)*. And this skill set is the core of AI engineering, in the place where your company is actually stuck.

**Fits your limits:** It uses only the approved hosted model. You can build the baseline from ticket metadata (queue changes) before any ticket text reaches an LLM. Triage routes tickets internally, so it's probably not customer-facing *(my guess: confirm with compliance)*.

## Alternatives
- **Docs Q&A bot.** It needs the same eval discipline, but it's harder: a wrong refund answer can reach customers, and judging free-text answers is fuzzier than checking a queue. Do it second, reusing the harness.
- **Ruled out for now:** running any ticket text through the LLM from the masked copy until the data team and compliance approve it *(your rule)*.

## One test for this week (about 3 hours)
1. **Support lead, 30 minutes, plus a data pull.** Count the tickets that were moved to another queue after the first assignment over the last 4 weeks, and split busy days from quiet days. Use the analytics copy (or the helpdesk's own reports) for counting only. Ask the lead which misroutes hurt most, such as delays or priority mistakes.
   - *Good result:* the misroute rate is clearly measurable and meaningful (I'd guess 10% or more on busy days), and the moved tickets carry the correct queue.
2. **Compliance officer, 20 minutes.** Bring that number and ask: "If we can show the agent's error rate against this baseline and keep a human confirming every route, what evidence would you need? And can the masked copy go through our approved model?"
   - *Good result:* they name the evidence they need and a route to approval for the data.

**What would change my mind:** misroutes turn out to be rare or cheap to fix, or the reassignment history doesn't record the correct queue. Either way, the docs bot becomes the better pick. The same applies if compliance won't allow any data path for LLM evaluation.

## What I guessed or couldn't check
- That your helpdesk keeps reassignment history, and which product it is. If it already sells a triage feature, compare that against building your own.
- Whether triage counts as customer-facing under your compliance rules.
- What the misroute rate actually is. The test above is meant to find out.

Want a second opinion on this pick, or on how to test it? Book a free 20-minute call with Wenxiang Chen, who made this skill: https://wenxiangchen.com/coaching/

I can go deeper with a build plan (eval harness, shadow mode, how to split the work between your two engineers), or write a one-page summary for your notes or your PM.
