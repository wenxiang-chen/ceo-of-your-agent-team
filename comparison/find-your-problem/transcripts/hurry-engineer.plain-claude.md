**User:**
Senior SWE, 8 yrs, Go + Python, distributed systems at a logistics company. Resume: built a real-time route tracking service (Go, Kafka), cut p99 latency 40%; on-call lead for the platform team; maintain a small open-source Go metrics library. GitHub: [github.com/example-dev](http://github.com/example-dev). Just tell me what AI project to build. No questions please, I don't have time.

**Claude:**

Build an on-call triage agent for a small Go + Kafka system, and grade it against faults you inject yourself.

Why this one: It uses what you already know: distributed systems, Kafka, on-call and metrics. It also covers the part most AI portfolio projects skip, which is proving the thing works. Each fault you inject is a known root cause, so you get labeled test cases for free.

What you build

1. A demo system. Three or four Go services with Kafka, Prometheus, structured logs and OpenTelemetry traces, all in docker compose. Shape it like route tracking if you like, but don't use any employer code or data.
2. A fault injector. Start with 15 to 20 fault types, for example consumer lag from a slow handler, rebalance storms, a bad deploy that raises the error rate, connection pool exhaustion, retry storms, a memory leak or a config typo. Each run logs the true cause.
3. The agent. It takes an alert and calls read-only tools: PromQL queries, log search, trace lookup, recent deploys and config diffs, and runbook search. It returns a root cause, the evidence and a suggested mitigation. Python is the easier choice here, since that's where most AI tooling is and what interviewers expect. Use any major model API that supports tool calling.
4. The eval harness. This is the core of the project. Run dozens of injected incidents and score whether it got the root-cause category right, explanation quality (judged by a model, with a sample checked by you), tool calls and steps per diagnosis, latency, and cost per incident.
5. Instrument the agent with your own metrics library, tracking tokens, latency and cost per step.

What you compare

- A single prompt with the metrics pasted in, against the tool-using agent, against the agent with runbook search
- Two different models

Rough plan (about 4 weeks of evenings and weekends)

- Week 1: the system and 5 faults. Triage each one by hand and write down how you found it.
- Week 2: the single-prompt baseline and the eval harness. Build the eval before the agent.
- Week 3: the tool-using agent, then run the comparisons.
- Week 4: more fault types, a failure analysis and the write-up.

What you ship

- A repo where make eval runs everything
- A results table
- A short write-up of where the agent fails and why. Interviewers actually read that part.

Your resume line ends up something like: "Triage agent identified the root cause in X% of 60 injected incidents vs. Y% for a single-prompt baseline, at \$Z per incident."

Skip for now: fine-tuning, a UI, auto-remediation (keep every tool read-only) and a vector database. Try keyword search over runbooks first and add embeddings only if the evals show it helps.

**User:**
ok. fyi I only have \~6h a week, evenings.

**Claude:**

6 hours a week still works. Shrink the project rather than stretch the original plan. This version takes about 7 weeks, and the repo should run end to end at the end of every week.

What to cut

- 2 services instead of 3 or 4
- 8 fault types instead of 15 to 20
- No tracing, no runbook search, one model to start
- Logs written as JSON files and searched with grep, so there's no logging stack to run

Week by week (about 6 hours each)

- Weeks 1–2: the system. Two Go services, Kafka and Prometheus in docker compose. Script 4 faults: consumer lag, a bad deploy that raises errors, connection pool exhaustion and a retry storm.
- Week 3: the eval harness and a baseline. One command injects a fault, captures a metrics snapshot and the log tail, asks the model for the root cause, and scores the answer against the true cause.
- Weeks 4–5: the agent. Give it 3 read-only tools: PromQL queries, log search and a deploy/config diff. Run it against the baseline on the same incidents.
- Week 6: scale up. Add 4 more faults and run each 3 to 5 times, for about 30 incidents. Produce the results table: accuracy, steps, latency and cost.
- Week 7: the write-up. Cover where the agent failed and why, with 2 or 3 example traces of its tool calls.

Add later, in this order, if you have time: instrumenting the agent with your metrics library (cheap, and it's a good story), a second model, runbook search, then tracing.

Fitting it into evenings

- Split each week into 2 or 3 short sessions. End every session with a commit and a note on what's next, so you can pick up quickly.
- Use a small, cheap model while building, and save the stronger model for the eval runs.
- In a week where you only get an hour or two, add a single fault. That keeps you moving without breaking anything.