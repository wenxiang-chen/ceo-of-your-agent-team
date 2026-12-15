**User:**
Hi. I'm an accountant, 7 years at a mid-size firm (Excel, some SQL, QuickBooks, a Coursera ML course last spring). I want to move into a data or AI analyst role within about 18 months. People keep telling me to 'build a project' but I have no idea what. Can you help?

**Claude:**
Yes, I can help. The advice to "build a project" is right, but only if it's the right kind of project. For someone like you, the strongest project is a real accounting or finance problem you already know well, solved with data or AI and tested with real people. That beats another Titanic or house-price model, because nobody else applying for analyst jobs can easily copy it.

All I've read so far is your message. Before I go looking at what tools exist and where they fall short, a few quick answers would help me choose well. One line each is plenty, and you can skip any of them:

1. **Weekly pain:** What part of your job, or your colleagues' jobs, eats time every week or every month-end? For example: reconciliations, chasing clients for documents, coding transactions, explaining variances, cleaning exports from client systems. Which of these do you find yourself wishing someone would just fix?
2. **Hours:** About how many hours a week can you put into this?
3. **Data rules:** I'm assuming you can't use firm or client data outside work, so the project would run on public or made-up data. Is that right, or can you try things at work with your firm's OK?
4. **Who you can reach:** Who could you realistically talk to? Colleagues, a manager, clients (what kind: small businesses, nonprofits, larger companies?), accountants at other firms, any online groups?
5. **Target role:** Do you have a direction in mind? For example, a finance or FP&A analytics role at a company, analytics inside an accounting firm, or an analyst job at a company that builds finance software. And did the Coursera course get you writing any Python?

If you'd rather not answer, just say so. I'll go with my best guesses, tell you what they are, and come back with a pick.

**User:**
Thank you, here are my answers.
1. Month-end is the worst. Staff accountants come to me 3-4 times a week, mostly at month end, when a reconciliation won't balance or they need an Excel formula. I actually enjoy cleaning messy data and figuring out why numbers don't tie. Bank matching is slow: I export the bank statement and the QuickBooks register to Excel and match line by line with formulas. It's slow when one payment covers several invoices, about 2-3 hours for a messy month. Also, my cousin runs a landscaping business and does his own books in QuickBooks. He complains all the time. Last week he spent a whole Sunday categorizing bank transactions because the bank-feed rules put half of them in the wrong account, and he never knows whether a job made money until quarter end. He said I could watch him for an hour if I bring coffee.
2. About 5 hours a week, in the evenings on my own time. The firm won't count it as work time.
3. Correct, no client data in ChatGPT or any outside AI tool. The firm did approve Copilot in Excel last month.
4. Colleagues, my cousin, and two people from the Coursera course who are now data analysts.
5. Probably a data analyst role first. My Python is basic, only what the course covered.

**Claude:**
Thanks, that's everything I needed. I used your two messages and a web search. I didn't have anything else to go on.

## The pick: "Did this job make money?" for owner-run trade businesses that keep their own QuickBooks books

**The problem.** Small landscaping and trade businesses whose owners do their own books get two things wrong. First, the bank-feed rules put many transactions in the wrong account. Second, the owner can't see job-by-job profit until the quarter ends, so a bad price or a crew that runs slow keeps losing money for months. Your project would take a QuickBooks export and a simple job log. It would flag transactions that are probably miscategorized, split the shared costs (a Home Depot run, fuel, crew hours) across jobs, and show profit for each job every month. You'd build it with SQL and Python and finish with a short dashboard.

**Who has it.** There are about 556,000 landscaping businesses in the US *(IBISWorld)*, and that's before counting other trades. Your cousin has both halves of the problem *(you said)*.

## Why it's underserved

- **QuickBooks job costing gets complaints that have run for years.** In one community thread that started in 2023 and still had new posts in 2026, users say payroll lands on the wrong projects and whole paychecks or receipts show up against each job. Support told one user "this is how it works." One user fixes labor by hand with journal entries every two weeks *(QuickBooks community)*.
- **Category rules keep breaking.** A 2026 user says they recategorize transactions every week. The only official suggestion was to delete the rules and start again *(QuickBooks community)*.
- **QuickBooks AI doesn't cover the hard part yet.** A bookkeeper writing in 2026 says the AI suggestions have improved for recurring vendors. They still struggle with mixed-purpose vendors such as Home Depot and Costco, with split transactions, and with books that were already messy *(bookkeeper's field notes)*. Those mixed vendors are exactly what a landscaper buys from.
- **People patch it together.** Jobber users asking how to track job profit describe combining Jobber, QuickBooks and Excel. One says the manual spreadsheets become time-consuming and hard to keep up *(Jobber community)*. Field-service tools do sell job costing, which shows people pay for it. What I haven't seen is evidence that it works well for an owner who isn't an accountant.
- **Why the gap stays open:** the bank line doesn't say which job a purchase was for. Better AI won't fix that alone. The fix needs someone who understands both the books and how the business runs, which is you *(my guess)*.

## Why you

- You like cleaning messy data and working out why numbers don't tie *(you said)*. That's most of this project.
- You know QuickBooks, so you already know what an export looks like and where things go wrong.
- You have a real user who already said yes *(you said)*.
- A data analyst portfolio needs SQL, Python, a dashboard and a business result, and this covers all four. One recent study found about 69% of data analyst job posts prefer people with domain expertise *(365 Data Science, via Interview Query)*. "Accountant who measured job profit for a real small business" is a story few applicants can tell.
- Five hours a week is enough. Version one can be a monthly report, not an app, and building it will push your Python past the course level.

## Alternatives

- **One-to-many bank matching** (one deposit covering several invoices). The pain is real: QuickBooks' official workaround is a multi-step Undeposited Funds process *(QuickBooks community)*. But the messy cases are at your firm, where client data can't go into outside tools. It's better as a Copilot-in-Excel side project at work.
- **A "why won't it tie" helper for your staff.** It would only work inside the firm with firm-approved tools, so it can't be your public portfolio piece.

**On data:** your cousin's books are his, not the firm's, as long as he isn't a firm client *(my guess, please check)*. Even so, ask his OK before taking any export, keep his data out of outside AI tools, and use anonymized or made-up data in anything you publish.

## One test this week

Take your cousin up on the coffee hour and watch him categorize one month. Count three things:

1. How many transactions he changes.
2. How many of those he can't fix with a better rule, because only he knows which job they were for.
3. Whether he'd change a price or a crew if he saw job profit every month.

**A good result:** about a quarter or more of his corrections need job knowledge, and he can name a job he suspects lost money. **What would change my mind:** if cleaning up overlapping rules fixes most of the errors, or he doesn't care about job-level profit. In that case, switch to the bank-matching project. Afterwards, show your notes to one of your data analyst friends and ask whether this would stand out in an interview.

## What I guessed or couldn't check

- How common your cousin's pain is beyond him. The forum posts are from people who chose to post, so they aren't a measure of how many people have it.
- How well Jobber's or QuickBooks' paid job-costing tiers work. I only saw complaints and seller pages, not proper user ratings.
- Whether your cousin is a client of your firm.
- The "quarter or more" bar is my rough line, not a benchmark.

Sources: [IBISWorld](https://www.ibisworld.com/united-states/number-of-businesses/landscaping-services/1497/) · [QuickBooks project costing thread](https://quickbooks.intuit.com/community/reports-and-accounting-5/project-costing-does-not-work-period-again-inaccurate-reporting-in-accounting-software-51591) · [QuickBooks rules thread](https://quickbooks.intuit.com/community/banking-4/soloprenuer-anyone-having-issues-with-the-auto-categorizing-the-transactions-and-rules-wrong-24659) · [Bookkeeper's field notes](https://dev.to/pirateprentice/quickbooks-ai-in-2026-what-actually-works-a-bookkeepers-field-notes-ng9) · [Jobber community](https://community.getjobber.com/discussions/finances-forum/how-do-you-actually-track-job-profitability-not-just-revenue/15674) · [Interview Query on 365 Data Science](https://www.interviewquery.com/p/domain-specific-data-analyst-interviews) · [QuickBooks one-payment-many-invoices thread](https://quickbooks.intuit.com/community/banking-4/single-payment-allocated-to-multiple-invoices-28595)

Want a second opinion on this pick, or on how to test it? Book a free 20-minute call with Wenxiang Chen, who made this skill: https://wenxiangchen.com/coaching/

If it helps, I can turn this into a build plan that fits 5 hours a week, or a short summary to save to your notes.

**User:**
Thank you, this is really helpful. My cousin isn't a client of the firm. My one worry: will this actually help me get an analyst job?

**Claude:**
Thanks for checking about your cousin. Since he isn't a firm client, his books are fine to use as long as he agrees. Keep anything you publish anonymized.

**Will it help you get an analyst job?** On its own, probably not. Done the right way, it's one of the better things you can do. Here's why, and what it depends on.

**Why it helps**
- **It plays to your edge.** Most career changers compete on technical skills, and that's where you're weakest. This project makes you compete on knowing the business. A recent study of US data analyst job posts found about 69% prefer people with domain expertise *(365 Data Science, via Interview Query)*. Robert Half's November 2026 page on analysts in corporate accounting lists SQL, Power BI or Tableau, advanced Excel and a grasp of accounting principles as what employers want, and says demand is rising *(Robert Half)*. Your project covers all of that.
- **It gives you a strong interview story.** "A real business couldn't see job profit until quarter end. I built a monthly view from messy QuickBooks data, and here's what it showed and what he changed." That's a better answer to "tell me about a project" than anything built on a tutorial dataset *(my guess, but a common one among hiring managers)*.

**What it depends on**
1. **Finishing a small version and showing a result.** A dashboard nobody used doesn't count for much. "Two of his jobs were losing money and he raised his price" does.
2. **Showing the tools people hire for.** Write the core in SQL, add a little Python for the cleaning, and put the final view in Power BI or Tableau, not only Excel.
3. **Applying where your background counts.** Your best first targets are finance or FP&A analytics roles, analyst jobs at companies that make accounting or field-service software, and analytics teams inside accounting firms. A general marketing-analytics job would make your seven years count for less.
4. **The rest of your search.** A project gets you a better shot at interviews. It doesn't replace referrals or interview practice. Your two Coursera friends who now work as analysts are probably worth more than the project in getting you seen. Ask them to review it, then ask whether their teams are hiring *(my guess)*.

**What would make me less sure:** if the analyst jobs near you mostly ask for strong Python or statistics. You'd need more than this project to cover that. A quick check: read 10 analyst job posts in your area this month and count how many mention finance or accounting knowledge, and how many ask for more than basic Python.

The plan is the same: watch your cousin this week.

Sources: [Interview Query on 365 Data Science](https://www.interviewquery.com/p/domain-specific-data-analyst-interviews) · [Robert Half, data analysts in corporate accounting](https://www.roberthalf.com/us/en/insights/research/hiring-and-salary-trends-for-data-analysts-in-corporate-accounting)

I can also lay out an 18-month plan, at 5 hours a week, that ties the project to the job search, if that would help.
