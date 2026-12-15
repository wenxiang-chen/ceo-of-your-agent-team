**User:**
Hi. I'm an accountant, 7 years at a mid-size firm (Excel, some SQL, QuickBooks, a Coursera ML course last spring). I want to move into a data or AI analyst role within about 18 months. People keep telling me to 'build a project' but I have no idea what. Can you help?

**Claude:**

Yes, I can help, and you're in a better position than "build a project" makes it sound. Your biggest asset isn't the ML course. It's seven years of knowing how financial data actually behaves: where it gets messy, where errors hide, and what a controller actually cares about. The best project for you is one that only someone with your background would think to build.

What makes a project count with hiring managers

- A real business question, not "I explored a dataset"
- Real, messy public data, not Titanic or Iris
- SQL and Python doing the work, with the cleaning shown
- A short write-up covering what you found, how sure you are and what you'd do next

Ideas that use your background

1. Duplicate-payment and accounts-payable anomaly detection on public spending data. Many cities and states publish their vendor payments as "open checkbook" data, and [USAspending.gov](http://USAspending.gov) covers federal spending. Run the tests an auditor would: exact and near-duplicate payments (matching vendor names that are spelled slightly differently), round-dollar amounts, weekend postings and Benford's law. Then rank which payments are worth a second look. Plenty of people build analyst portfolio pieces, but few can build this one with an accountant's eye.
2. Financial statement analysis from SEC filings. The SEC publishes structured financial statement data taken from company filings. Pick a sector, compute ratios over time, and flag companies whose numbers move strangely, like receivables growing much faster than revenue. This is good for building SQL depth and makes a natural base for a dashboard.
3. An "AI analyst" project: an LLM versus you on a bookkeeping task. Take a few hundred transactions or invoices and label them yourself, either by GL category or by fields like vendor, date, amount and tax. Then have an LLM do the same and measure where it's right, where it's wrong and where it's confidently wrong. Much of the real work in AI-analyst roles is judging whether a model's output can be trusted. You're the one who knows what a correct answer looks like.
4. A dashboard someone would actually use. For example, build a spending or cash-flow dashboard in Power BI or Tableau on top of #1 or #2. Many analyst job postings ask for one of these tools by name.

You don't need all four. One solid project, probably #1, in the next 2–3 months is a good start. Follow it with a second one that leans toward the role you're targeting. Together with getting comfortable in Python and going deeper in SQL, that's plenty for 18 months.

One more thing to check: does your firm have an audit analytics, advisory or data team? An internal move is often the fastest route. So is a project at work, as long as client data stays out of anything public.

A few questions so I can narrow this down:

- Are you leaning toward data analyst roles (SQL, dashboards, reporting) or AI analyst roles (working with LLMs and models)? Or are you not sure yet?
- How many hours a week can you realistically put in?
- How comfortable are you with Python right now?

**User:**
Not sure yet, probably data analyst first. Maybe 5 hours a week, evenings, my firm won't count it as work time. Python is basic, just what the Coursera course covered. And a project at work is tricky, we can't put client data into ChatGPT or any outside AI tool. The firm did approve Copilot in Excel last month.

**Claude:**

That's enough to plan around. Five hours a week for 18 months comes to roughly 350–400 hours. That's enough for two good projects, working SQL and Python and one BI tool, as long as you skip anything that doesn't move you toward the job.

Do the first project on public data, on your own timeProject #1, the payment anomaly detection on open checkbook data, fits best. The data is public, so client confidentiality doesn't come into it, and you can use any AI tool as a tutor along the way. Do type the code yourself, though, since interviews test what you can do without help.

A rough plan at 5 hours a week

- Weeks 1–6: SQL. Pick one city's or state's vendor payment data and load it into DuckDB or SQLite. Both are free and run on your laptop. Then write the auditor's tests as SQL queries: exact duplicates, the same vendor and amount within a few days, round amounts and weekend postings. You already know what the tests should be, so you're only learning to write them in SQL.
- Weeks 7–12: Python. Redo the cleaning in pandas and add fuzzy vendor-name matching, so "ACME Inc" and "Acme, Inc." count as one vendor. Add a Benford's law check and a few charts. Put it all on GitHub with a one-page write-up.
- Months 4–6: a dashboard. Build one in Power BI or Tableau on the same data.
- Months 7–11: a second project. Do the SEC financial data, or the LLM evaluation if AI is pulling at you by then.
- Months 12–18: apply. Practice SQL interview questions alongside.

Use work too, within the rulesA portfolio helps, but "I automated X at my job" is often the stronger resume line, and it needs no outside AI tool. Find one recurring, tedious task, like a monthly reconciliation or a report you rebuild by hand. Automate it with Power Query, Copilot in Excel or both, and write down how many hours it took before and after. That's a real data analyst accomplishment, and you'd be doing it as part of your job, with tools your firm already approved.

If your Excel has Python in Excel, it's a good way to practice pandas on work problems. Check with your firm first, though, because it runs in Microsoft's cloud.

Want help getting started? Tell me two things:

- which city or state you'd like to look at (or I can suggest a few with good data)
- whether you're on Windows or a Mac, since Power BI Desktop only runs on Windows

Then I'll sketch your first week: where to download the data, how to load it and your first three queries.

**User:**
Not sure. It sounds useful, but will it actually help me get an analyst job? That's the part I'm unsure about.

**Claude:**

Fair question. Honestly, a project alone probably won't get you the job. Here's where it helps and where it doesn't.

What a project does

- It gives you something specific to talk about in interviews. "Tell me about a time you worked with messy data" is a standard question, and right now every answer you have comes from accounting.
- It shows you can actually use SQL and Python. That matters most for career changers who've never had "analyst" in their title.
- It builds the skills themselves. Many analyst interviews include a SQL test, and working on a real project is the best practice for it.

What it doesn't do

- Recruiters skim resumes quickly, and most won't click a GitHub link. The project helps once you're in the interview, not before.
- It doesn't replace experience. Your seven years are what gets you shortlisted.

What usually moves the needle more for someone like you

1. Aim at roles where accounting counts. Think finance data analyst, FP&A analyst, audit or forensic analytics, revenue or billing analyst, or analyst roles at fintech and accounting-software companies. In those roles you aren't a beginner competing with new grads. You're an accountant who can also work with data, which is much rarer.
2. Bring evidence from work. An automation you built at your job, with the hours it saved, often reads as stronger than any side project.
3. Talk to people. Referrals and conversations with people already in those roles get you interviews far more reliably than cold applications.

A cheap way to check before you commit 350 hoursSpend this week's 5 hours on two things:

- Read 15–20 job postings for roles you'd actually want, and note what they keep asking for.
- Message 2–3 people who made a similar move, such as former colleagues, alumni or people on LinkedIn, and ask what got them hired.

If what you find comes down to SQL, a BI tool and finance knowledge, the plan stands. If it points somewhere else, we change the plan before you've spent months on the wrong thing.

Would it help if I put together search terms for those postings, or drafted a short message you could send to people?