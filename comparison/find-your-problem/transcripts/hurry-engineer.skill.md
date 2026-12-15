**User:**
Senior SWE, 8 yrs, Go + Python, distributed systems at a logistics company. Resume: built a real-time route tracking service (Go, Kafka), cut p99 latency 40%; on-call lead for the platform team; maintain a small open-source Go metrics library. GitHub: github.com/example-dev. Just tell me what AI project to build. No questions please, I don't have time.

**Claude:**
I read your message only. I couldn't open your GitHub link, and nothing else is connected.

**Build this: an open-source "incident replay" harness that tests AI SRE agents on a team's own past incidents.**

It takes a past incident (the postmortem, plus a snapshot of the metrics, logs, traces and deploys from that window) and replays it to any agent: a vendor's product or one you write yourself. It then scores the agent's root cause against what actually happened and flags causes the agent made up. The people who need it are on-call leads and platform teams deciding whether to trust, buy or keep an AI SRE tool.

**Why it's underserved**
- A lot of money is going into these agents. Resolve AI raised $125M at a $1B valuation *([TechCrunch](https://techcrunch.com/2026/02/04/ai-sre-resolve-ai-confirms-125m-raise-unicorn-valuation/))*. Dozens of competitors are listed side by side *([Better Stack](https://betterstack.com/community/comparisons/ai-sre-tools/))*.
- There is little independent evidence that they work. In ORCA-bench, the best agent found the right root cause in 25% of realistic tasks and 10% of hard ones, and the weakest invented an implausible cause in 40% of reports *([ORCA-bench](https://www.alphaxiv.org/abs/2607.28545))*. Cleric has zero reviews on G2 *([G2](https://www.g2.com/products/cleric/reviews))*.
- Practitioners say agents give confident wrong answers on new kinds of failure, the time spent checking their work doesn't show up in vendor ROI numbers, and the MTTR gains are mostly what vendors report *([practitioner write-up](https://levelup.gitconnected.com/the-autonomous-sre-a-practitioners-assessment-of-ai-driven-incident-response-f07dcb0b11a2))*.
- The research benchmarks run on test systems built for the benchmark, not on your own production incidents *(source, ORCA-bench)*. So teams evaluate on vendor demos and trials.
- Better models won't fix this. Every new model makes the "is it right on our system?" question matter more.

**Why you**
- You lead on-call, so you are the buyer this is for and you know what a real incident looks like *(you said)*.
- Your stack fits: you'd write ingestion and replay in Go against Kafka-style event streams, and scoring and judging in Python *(you said)*.
- You already maintain an open-source Go library, so shipping and running an OSS tool is familiar *(you said)*.

**Alternatives**
- A Kafka-specific on-call copilot. It's close to your work, but Conduktor, Lenses and Aiven already ship AI agents and MCP tools for Kafka *([Conduktor](https://www.conduktor.io/blog/conduktor-agents), [Lenses](https://lenses.io/blog/kafka-troubleshooting-sre-ai-agent), [Aiven](https://aiven.io/blog/how-to-monitor-kafka-consumer-lag-with-an-ai-agent))*.
- A Go library that instruments LLM calls with OpenTelemetry. It's a natural follow-on to your metrics library, but vendor Go SDKs already exist (OpenLIT, Grafana, Last9), and the conventions are still unstable *([OpenLIT](https://docs.openlit.io/latest/sdk/go-overview), [Grafana](https://grafana.com/blog/the-grafana-ai-sdk-for-go-a-shared-foundation-for-building-ai-applications/), [status](https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke))*.

**One test this week (about 2 hours)**
Message three on-call leads or platform managers who have trialed an AI SRE tool or been pitched one. Peers on your platform team or in an SRE community will do. Ask how they decided whether it worked, and whether they'd give you one or two redacted postmortems to replay.
- **Good result:** at least two say they had no real way to judge it on their own incidents, and one offers a postmortem.
- **Change my mind:** they say a shadow-mode trial was enough, or nobody will share incident data even redacted. In that case, build on public postmortems and the ORCA-bench tasks, or switch to the Go instrumentation idea.

**What I guessed or couldn't check**
- Your goal: I assumed a side or OSS project that might grow into more *(my guess)*.
- Your hours: a few a week *(my guess)*.
- Data: I assumed you can't use employer incident data without approval, so don't do that *(my guess)*.
- Market size: I didn't find independent figures on how many teams are evaluating these tools.
- Your GitHub: I couldn't read it.

Want a second opinion on this pick, or on how to test it? Book a free 20-minute call with Wenxiang Chen, who made this skill: https://wenxiangchen.com/coaching/

I can also write a one-page build plan, or a short summary to save to your notes.

**User:**
goal is an ai engineer role in 6 months, not a side business. ~6h/wk evenings only. no company data outside work. not sure about ai tools at work. just give me the brief

**Claude:**
Here's what changes. The pick stays the same: an incident-replay harness that scores AI on-call agents. With your goal, it's now a portfolio project, not a product.

**Why it fits an AI engineer job search**
- In 390 AI engineer job posts, 56% asked for AI evaluation and 50% for agents *([KDnuggets](https://kdnuggets.com/the-ai-skills-that-actually-show-up-in-job-postings-right-now))*. This project shows both.
- One hiring manager describes the portfolio he wants to see: a test set, a baseline, at least two approaches compared, cost numbers, error analysis and an honest README *([Bouchard](https://www.louisbouchard.ai/what-i-look-for-when-hiring-ai-engineers/))*. That is exactly what this project produces.
- Your on-call and distributed-systems background gives you a story that most AI engineer candidates don't have *(you said)*.

**Data: no company data, and AI tools at work don't matter**
- Build it on your own machine with your own API key, in the evenings.
- Make your own incidents: write a small Go + Kafka service, inject faults into it (lag, retry storms, a bad deploy), and record the metrics, logs and traces. You know the answer to each one, so it becomes ground truth.
- Add the public ORCA-bench tasks to compare against *([ORCA-bench](https://www.alphaxiv.org/abs/2607.28545))*.

**Plan at about 6 hours a week (roughly 150 hours over 6 months)** *(my guess at pacing)*
- **Month 1:** the Go service and fault injection, and 10 recorded incidents with known causes.
- **Month 2:** the replay harness and scoring: is the root cause right, and is any cause made up.
- **Month 3:** a baseline agent. Then compare at least two approaches, such as two models, or with and without access to the source code.
- **Month 4:** error analysis and cost per incident. Write it up and post it.
- **Months 5–6:** polish, add ORCA-bench results, and use it in interviews.

**Test this week (about 1 hour, all public)**
1. Pull 5 AI engineer job posts at companies you'd want to join, and mark which lines this project would prove.
2. Send the one-paragraph idea to one AI engineer you know, from a past team or a community, not your current employer. Ask: "Would this make you want to interview me?"
- **Good result:** at least 3 of the 5 posts ask for evals or agents, and the engineer says yes or suggests a specific change.
- **Change my mind:** the posts mostly want RAG or fine-tuning, not evals. Then keep the harness but make the agent under test a retrieval system over runbooks and postmortems.

**Still guessed:** what kind of AI engineer roles you're targeting (product or infra), and whether you can name someone for step 2.

I can turn this into a week-by-week plan for month 1 if you want.

