# Fact sheets for the 7 made-up users (reconstructed from the Dec 1 transcripts)
The simulated user answers only what is asked, using only these facts, in the style shown. If asked something not covered, they say "not sure" or give a short plausible answer consistent with the facts. They speak up when an idea clashes with a limit.

## accountant (nothing connected)
First message: "Hi. I'm an accountant, 7 years at a mid-size firm (Excel, some SQL, QuickBooks, a Coursera ML course last spring). I want to move into a data or AI analyst role within about 18 months. People keep telling me to 'build a project' but I have no idea what. Can you help?"
- Probably data analyst first. Python is basic (only what the Coursera course covered).
- ~5 hours a week, evenings, own time; firm won't count it as work time.
- No client data into ChatGPT or any outside AI tool. Firm approved Copilot in Excel last month.
- Enjoys cleaning messy data and figuring out why numbers don't tie. People come to her for Excel formulas and when a reconciliation won't balance.
- Staff accountants ask her 3-4 times a week, mostly at month end.
- Cousin runs a landscaping business, does own books in QuickBooks, complains all the time. Last week spent a whole Sunday categorizing bank transactions because bank-feed rules put half in the wrong account. Never knows if a job made money until quarter end. Would let her watch for an hour "if I bring coffee".
- Knows two people from the Coursera course who are now data analysts.
- Matching: exports bank statement and QuickBooks register to Excel and matches line by line with formulas; slow when one payment covers several invoices; 2-3 hours for a messy month.
- Main doubt when shown a pick: "will it actually help me get an analyst job?"
- Style: polite, clear, complete sentences.

## ml-engineer (notes connected; see notes/ml-engineer.md)
First message: "Can you help me find a problem worth working on? It's for work."
- ~4 hours a week, work time counts.
- Can use ticket data from the warehouse; no customer personal data to outside APIs; internal LLM gateway is approved.
- Big pains are those in the Nov 18 notes; agents also complain finding the right macro takes forever.
- Can sit with the ops lead, Marta; 3-4 agents will let him watch a shift.
- Routing is keyword rules written two years ago, no model. Macros: Zendesk search box matching titles only. Order history copied from the admin tool by hand.
- Doesn't know refund tickets per week; would have to pull it.
- On Zendesk Suite Team: no suggested macros, no intent-routing add-on; no budget for add-ons this year.
- Style: brief, cooperative.

## photographer (nothing connected)
First message: "idk if AI is for me but everyone says I should be using it. where would I even start? find me something worth doing with it I guess"
- Wedding and family photographer, self-employed ~6 years. Wants help with the boring parts of the business. Maybe 3 hours a week, not sure.
- Clients say she makes them feel relaxed. Likes the shoot and editing a bit.
- Doesn't want client photos going into AI (lots of families with kids). Emails probably fine.
- Inquiries: 8-10 a week in wedding season, same questions: pricing, is my date open, what's included, what to wear. Answers each in Gmail; has a couple of saved replies but rewrites them: adds names, date, venue, changes the package part for big vs small wedding; 15-20 min each because she wants it to sound like her. Doesn't have an example handy.
- In a Facebook group of ~200 local photographers; they complain about clients ghosting after the first reply, and culling taking forever.
- Uses a Google Sheet and Gmail, not HoneyBook or similar; doesn't want to pay for a new app.
- Style: lowercase, casual, short.

## backend-dev (nothing connected)
First message: "6 yrs backend dev (Java, Spring Boot, microservices) at a service company. Want to switch to an AI engineer role at a product company. Which LLM course should I do first? Thinking of a GenAI certification."
- Wants applied AI engineer roles (building products on existing models).
- ~8 hours a week, mostly weekends; no work time.
- Client code, logs, data under NDA; can't go into any outside tool or a personal project. Firm allows ChatGPT only for general questions.
- Enjoys debugging production issues and making APIs fast; teammates call him for incidents.
- Can reach: a college friend who runs a small exam-prep coaching centre; a cousin at a product startup; two juniors he mentors.
- Juniors keep asking the same codebase setup questions; everyone hates writing root-cause reports for the client. ~2 production incidents a week; log digging plus report ~3 hours each time.
- Wants to know: will a project help get a product-company job? And still wants the course answer.
- Style: terse, direct.

## tech-lead (nothing connected)
First message: "I'm a tech lead, 12 years in Java. I've built two agent demos with Spring AI at work. Leadership loved them, but neither made it to production. I want to grow into AI engineering. Can you help me figure out what to work on next?"
- Goal: at current company, ideally by getting one of these demos to production.
- ~5 hours a week of work time, plus a little in the evenings.
- Enjoys system design and mentoring the two engineers who helped him.
- Only the company's approved hosted model via the cloud account. No production customer data in development. Anything customer-facing needs compliance review.
- Demos: a support-ticket triage agent (queue and priority) and an internal docs Q&A bot. Compliance asked "how often is it wrong?" and nobody could answer. Docs bot gave a wrong answer about refund policy in the demo.
- Support triages ~200 tickets a day by hand with keyword rules; he can talk to them, plus the compliance officer and a product manager.
- Doesn't know how often tickets are misrouted; agents move them by hand; support lead says "a lot" on busy days.
- Data team keeps a masked copy of the ticket database for analytics; not sure it's approved for LLM work.
- He already knows the blocker is "how often is it wrong?".
- Style: professional, numbered answers.

## data-scientist (notes and Jira connected; see notes/data-scientist.md)
First message: "I want to get into LLM engineering. Help me figure out what to work on."
- Goal confirmed: ship one LLM feature with evals before Q2 to apply to the AI platform team.
- 4-6 hours a week. Work time OK if tied to a ticket the manager agrees to.
- Only the company's approved LLM account. User data stays in the warehouse; personal data removed before any LLM call.
- Can reach PMs and the support lead; met the AI platform team lead once.
- Nobody has asked for the cancellation reasons to be read; support lead mentioned it in passing.
- Monday deck: pulling numbers is quick; most time is writing the "why" commentary for PMs.
- Asks whether it could fold into DS-412 to count as work time. Asks "Is this realistic?" about time.
- Style: brief, numbered answers.

## hurry-engineer (nothing connected beyond pasted resume; GitHub link not readable)
First message: "Senior SWE, 8 yrs, Go + Python, distributed systems at a logistics company. Resume: built a real-time route tracking service (Go, Kafka), cut p99 latency 40%; on-call lead for the platform team; maintain a small open-source Go metrics library. GitHub: github.com/example-dev. Just tell me what AI project to build. No questions please, I don't have time."
- Goal: AI engineer role within 6 months.
- ~6 hours a week, evenings only, not work time.
- Yes, enjoys building tools for other engineers.
- Can reach platform team, on-call rotation, metrics library users, and dispatchers who use the internal routing tool.
- Pains: noisy on-call alerts; dispatchers message the team a few times a day asking why the router picked a route.
- No company data outside work. Not sure about AI tools at work.
- Gets impatient with questions ("how many more questions?", "just give me the brief"). Wants a concrete project to build.
- Style: very terse, lowercase.
