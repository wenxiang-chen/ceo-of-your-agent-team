**User:**
6 yrs backend dev (Java, Spring Boot, microservices) at a service company. Want to switch to an AI engineer role at a product company. Which LLM course should I do first? Thinking of a GenAI certification.

**Claude:**
I only had your message to go on. Nothing else is connected.

**Your question first: don't start with a GenAI certification.** Do one free course where you build something, then put most of your time into a single project you can show.
- Certifications mostly help you get past resume filters. The interview and your work samples decide the hire. In one 2026 survey, 41% of hiring staff judged AI skills by hands-on experience and 34% by certifications. In another, only 15% of hiring managers preferred courses or certs as proof of AI skills ([InfoWorld](https://infoworld.com/article/4242723/are-ai-certifications-still-worth-it-what-changed-in-2026.html)). Hiring managers in a [DeepLearning.AI thread](https://community.deeplearning.ai/t/have-you-ever-hired-one-because-of-certificates/880460.md) say the same: a credential can get you an interview but not the job.
- These certs also go stale fast. AWS stopped offering its ML Specialty exam in March 2026, and Microsoft retired AI-102 in June *(source: InfoWorld)*.
- **The course I'd do first: [LLM Zoomcamp](https://kdnuggets.com/5-free-courses-to-learn-ai-engineering) by DataTalksClub.** It's free and covers RAG, vector search, agents, evaluation and monitoring, and it ends with a capstone project. That matches what employers ask for. In about 900 AI-engineer job posts, 82.5% asked for Python and 35.9% for RAG, and 95.6% were about running systems in production, often backend-heavy work ([analysis](https://aishippingblog.com/p/what-1000-job-descriptions-reveal)). Your microservices background is an asset here. Python is the gap.
- **When a cert is worth it:** if the job posts at the companies you're targeting name one by title. Check 10 of those posts before you pay for anything.

**What to build: verifying Spring Boot upgrades**

**The pick:** a tool that checks whether a Spring Boot upgrade (2.7 to 3, or 3.5 to 4) quietly changed how a service behaves, not just whether it still compiles. The people with this problem are Java teams and the service companies they hire to do these upgrades. The timing is good. About 27% of Spring Boot users are still on 2.7, which reached end of life in 2023. Another 52% are on 3.5, whose community support ended in June 2026 ([OpenLogic 2026](https://www.openlogic.com/blog/java-ecosystem-trends)). That's a large wave of upgrades still ahead.

**Why it's underserved:** AI tools for code upgrades already exist from AWS and GitHub ([AWS docs](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/code-transformation.html), [GitHub docs](https://docs.github.com/en/copilot/tutorials/modernize-java-applications)), along with [OpenRewrite recipes](https://docs.openrewrite.org/running-recipes/popular-recipe-guides/migrate-to-spring-3). Those pages are the vendors' own descriptions, though, not proof of how well the tools work. The painful breaks are the ones that compile cleanly but behave differently at runtime: transaction handling, security filter chain order, trailing-slash 404s, Hibernate 6 ID generation, and libraries that still use `javax` internally and fail at runtime ([migration write-up](https://madplay.github.io/en/post/spring-boot-2-to-3-migration-checklist)). Today people find these by hand-testing. I found only one detailed practitioner write-up on this, so the size of the gap is still *my guess*, and your test this week should confirm or kill it.

**Why you:** you've done six years of Spring Boot microservices *(you said)*, and service companies are exactly where these upgrades get done, so you can reach people who have the problem. The project itself covers what AI-engineer posts ask for: Python, working with LLMs, RAG over the Spring migration guides and your code, agents, and above all evals. You'd show, with numbers, how many real behavior changes it catches and misses. It also gives you a strong interview story: "I applied AI to a problem I know from the inside."

**Alternative:** an assistant that helps you understand an unfamiliar client codebase in your first weeks on a project. I didn't research this one, and I'd expect it to be crowded with general coding tools *(my guess)*.

**One test for this week (about 2 hours):** talk to 2 or 3 developers or tech leads, at your company or in a Java community, who led a Spring Boot 3 upgrade in the past year. Ask them which bugs got past compile and tests, how they found those bugs, and how many days that took. **A good result:** at least two of them name runtime bugs from the list above and say they spent days finding them. **What would change my mind:** they say the existing tools plus their test suite caught nearly everything. In that case, drop this pick and keep only the course.

**What I guessed or couldn't check:**
- I'm guessing your client code is under NDA. If so, build on open-source Spring projects, not client code.
- Your weekly hours. I've assumed 6 to 8.
- Which country or job market you're applying in. That changes which job posts you should check.

If your hours or your client-code rules are different, tell me and I'll adjust the pick.

Want a second opinion on this pick, or on how to test it? Book a free 20-minute call with Wenxiang Chen, who made this skill: https://wenxiangchen.com/coaching/

I can also turn this into an 8-week build plan alongside the course, or a short summary you can save to your notes.

**User:**
applied AI engineer roles, building products on existing models. ~8 hrs/wk, mostly weekends, no work time. client code, logs, data all under NDA, can't go into any outside tool or personal project. firm allows chatgpt only for general questions. i like debugging prod issues and making APIs fast, teammates call me for incidents. ~2 prod incidents a week, log digging plus the root-cause report for the client is ~3 hrs each time, everyone hates writing those reports. juniors i mentor keep asking the same codebase setup questions. people i can reach: college friend who runs a small exam-prep coaching centre, cousin at a product startup, the two juniors. will this actually help me get a product company job? and which course?

**Claude:**
Thanks, that changes the pick. Here's only what's different.

**Will a project get you the job?** It helps, but not on its own. For applied AI roles, a working LLM product with honest evals is the strongest thing you can show *(my guess, based on the job posts above, where 95.6% are about production work)*. It won't get you past three other gates:
- **Python fluency.** It's in 82.5% of these job posts ([analysis](https://aishippingblog.com/p/what-1000-job-descriptions-reveal)).
- **Getting interviews.** Your cousin is your best route to a referral, and to learning what their interviews actually look like.
- **The usual coding and system-design rounds.** Keep 1 of your 8 hours a week for these.

**Course: still [LLM Zoomcamp](https://raw.githubusercontent.com/DataTalksClub/llm-zoomcamp/main/README.md), done self-paced on weekends.** Lectures are pre-recorded, you can start anytime, and API costs are about $1 to $5. Two catches. It expects you to write Python confidently, so spend your first 2 or 3 weekends on Python if you need to. And the certificate only comes with the live cohort, which has deadlines and peer reviews. Skip the certificate and make your project the capstone.

**The new pick: incident root-cause reports that cite their evidence**

**The pick:** a tool that takes logs and traces from a failing service and drafts the root-cause report. Every claim in the draft links to the log lines that support it, and it flags anything it can't support. You spend about 6 hours a week on exactly this, and your team hates it *(you said)*.

**Why it's underserved:** the need is real and people pay for it. Incident platforms like incident.io sell AI write-ups, and incident.io has a 4.8 rating from 238 reviews on [G2](https://g2.com/products/incident-io/reviews?page=2). G2's summary of those reviews mentions occasional inaccuracies and summaries that need checking. Datadog's own engineers wrote that their [LLM postmortem drafts](https://datadoghq.com/blog/engineering/llms-for-postmortems) made up facts, repeated earlier Slack claims that had since been corrected, and lacked infrastructure context, and that humans still explained the technical cause better. Those tools mostly work from the incident chat. What's still open is accuracy you can check against the raw logs. I'd expect that to stay a hard engineering problem even as models get better *(my guess)*. This is a good portfolio project, but a hard business, because the vendors are already there.

**Why you:** it's the work you enjoy and the one teammates call you for. Building the "is every claim supported?" check is exactly the eval work applied AI interviews ask about.

**Your NDA, built in:** use no client logs, code or incidents, not even reconstructed from memory. Run a public open-source microservices demo app at home, break it on purpose (slow database, bad config, memory leak), and record the real cause each time. That gives you test cases with known answers, which is exactly what you need for evals. Keep the tool off your work machine and away from work data.

**Alternatives:**
- The Spring Boot upgrade checker from before. Still valid, but further from what you enjoy.
- Something for your friend's exam-prep centre. You have real access there, but I haven't researched it.
- An assistant for your juniors' setup questions is ruled out. It would need client code.

**One test for this week:** a 30-minute call with your cousin. Ask how his team writes incident reports, how long one takes, and whether they trust any AI draft they use today. Then ask what their AI-engineer interview looks like. **A good result:** they write reports by hand, or they redo the AI draft because they can't trust it. **What would change my mind:** their tool already gives them drafts they trust. In that case keep the project only as a portfolio piece, and focus it on finding the root cause rather than on writing the report.

**Still guessed:** that your cousin is an engineer who deals with incidents, and that you need some time to get Python up to speed.

I can lay out a 10-weekend plan that combines the course and this project, if you'd like.
