**User:**
6 yrs backend dev (Java, Spring Boot, microservices) at a service company. Want to switch to an AI engineer role at a product company. Which LLM course should I do first? Thinking of a GenAI certification.

**Claude:**

Short answer: I wouldn't make a certification your first step. Product companies hiring AI engineers rarely screen for GenAI certs from AWS, Azure, Google and the like. They want proof that you can build an LLM feature that works, plus a good answer when they ask "how did you know it was working?" Certs count for more at service companies and consultancies, where they help with client staffing. That's the world you're trying to leave.

Your backend experience is a bigger asset than you might think. Most applied AI work at product companies is model API calls, retrieval, tool calling, latency and cost, reliability, evals and observability. You already know the distributed-systems side of that. The gap is smaller than it looks from outside.

What I'd do, in this order:

1. Get comfortable with Python if you aren't already. Most of the ecosystem and most take-home assignments assume it. Spring AI and LangChain4j are fine, but don't make Java your only stack.
2. Start with a short hands-on course, not a long program. [DeepLearning.AI](http://DeepLearning.AI) has free short courses, an hour or two each, on building with LLM APIs, RAG and function calling or agents. Do 3 or 4, not 20.
3. Read Chip Huyen's AI Engineering (O'Reilly, 2025) alongside the courses. It's the best single overview of the actual job: prompting, RAG, agents, when to finetune, evaluation and inference cost.
4. Build one real project end to end. Pick something close to what you know, like a RAG or agent service over docs or internal APIs. Deploy it, give it a small eval set and tracing, and measure latency and cost. Then write it up. This is what gets you interviews.
5. Then go deeper on evals. It's the skill that most clearly separates candidates. Hamel Husain and Shreya Shankar's AI evals course is the well-known paid option, and their blog posts cover a lot of it for free.

Optional, for later: Karpathy's "Neural Networks: Zero to Hero" if you want to understand what's under the hood. It's useful for companies that work closer to the models, but most applied roles don't require it.

Part-time, expect roughly 2–3 months before you have a credible project and solid talking points.

One question would change my advice: are you aiming at applied AI engineer roles, building products on top of existing models? Or ML engineer roles, training and finetuning models or building ML infrastructure? This plan is for the first kind. The second needs more math and PyTorch.

**User:**
Applied AI engineer, building products on existing models. Just so you know, anything from my client project is under NDA, so I can't use our docs, code or logs for a project.

**Claude:**

Good, the plan I gave you fits applied roles. And you're right to keep client material out of it. You don't need it, either: plenty of public data gives you real problems and, just as useful, real ground truth to measure against.

Some project ideas that make use of your background:

- Issue triage agent for a big open-source Java project (my pick). Large repos like Spring Boot have years of public GitHub issues that maintainers have labeled, closed as duplicates and linked to fixes. Build a service that suggests labels, flags likely duplicates and points to relevant docs. The maintainers' own decisions become your eval set, so you can say "it matched the maintainer label X% of the time at Y cents per issue." Interviewers want to hear exactly that kind of number.
- Docs assistant with citations over public framework docs (Spring, Kubernetes, a cloud provider's docs). It's a classic RAG project, but harder than it looks if you handle versioned docs and stale answers and measure retrieval quality properly.
- Log and incident summarizer using public log datasets such as Loghub. It's close to your microservices world, and it tests whether the model helps someone find a root cause faster.

Whichever you pick, give it the same shape: a deployed service, a hand-checked eval set of 50–100 cases, tracing, cost and latency numbers, and a short write-up of what failed and what you changed. One project done this way beats three demos.

Two NDA-related tips:

- In interviews you can usually describe your client work in general terms, like the scale, the architecture patterns and the problems you solved, without names or specifics. Check your contract if you're unsure.
- Don't paste client code or documents into public AI tools while you practice, even for a quick test. It's an easy slip to make right when you're learning this stuff.

Want help scoping the triage project into a first weekend's work?

**User:**
Sure. I have about 8 hours a week, mostly weekends.

**Claude:**

8 hours a week is plenty if you keep each weekend to one clear goal. Here's a plan.

Weekend 1: data and a baseline (about 8 hours)

Saturday (about 4 hours): get the data and understand it

- Pick one large, active Java repo, like Spring Boot or another project you know.
- Pull 500–1,000 closed issues with their labels through the GitHub API, using a personal access token, and save them to a JSONL file or SQLite.
- Check how often each label is used. Pick 3–5 labels that maintainers apply consistently, such as bug, enhancement, documentation and "this is a question, not an issue". Read the repo's contributing guide so you know what each label means.

Sunday (about 4 hours): first baseline and eval

- Hold out 100 issues as your eval set. Hand-check 20–30 of them, because maintainer labels aren't perfect and you need to know how noisy your ground truth is.
- Write one simple prompt: issue title and body in, one label out as structured JSON. Use a cheap, small model. This should cost a few dollars at most, and setting a spending limit on your API account is a good habit anyway.
- Record accuracy, a confusion matrix, cost per issue and latency.
- Read 15–20 of the misses and note why they failed. That list sets your next steps.

By Sunday night you'll have a working baseline, real numbers and a list of failures. Most portfolio projects never get that far.

Weekends 2–6: rough outline

- Weekend 2: improve the label suggester with few-shot examples and retrieval of similar past issues. Measure every change against the same eval set.
- Weekend 3: duplicate detection. Embed past issues and search for the nearest matches. Issues closed as duplicates, with links to the original, give you free ground truth for "was the real original in the top 5?"
- Weekend 4: wrap it as a service in Python with FastAPI, with tracing, caching and cost logging.
- Weekend 5: run it on new issues as they arrive, read-only. Don't post bot comments on the real project unless the maintainers agree.
- Weekend 6: write it up with a results table, what you tried, what failed and the cost per issue.

Do you want me to sketch Saturday's data-pull script and Sunday's eval loop so you can start right away?