**User:**
I want to get into LLM engineering. Help me figure out what to work on.

**Claude:**
I read your connected notes (About me, 2027 goals, your Nov 20 1:1 and the Nov 12 CS sync) and your Jira tickets. There was enough there that I didn't need to ask you anything first. My guesses are listed at the end.

## The pick: turn the ~2,000 monthly cancellation reasons into a churn-reason classifier, tested with evals, that feeds your Monday deck

**The problem:** Support exports about 2,000 free-text cancellation reasons a month and nobody reads them *(your notes, CS sync)*. Meanwhile you spend about 3 hours a week building the churn insights deck for PMs (DS-398) *(your Jira)*. The data that explains *why* people churn is sitting next to your deck and isn't being used.

**What to build:** an LLM pipeline that tags each reason with a churn theme (price, missing feature, bugs, switched to a competitor and so on). It should also have a small labeled test set and an eval harness that tracks accuracy, agreement with human labels and drift in the themes. The output becomes a recurring section of the Monday deck.

**Why it's worth doing now:** It's what the AI platform team says it hires for: people who have "shipped an LLM feature with evals," and they're hiring in Q2 *(your notes, Nov 20)*. Your manager will give you time if the work is tied to a ticket *(your notes)*, and DS-398 is one. It also matches your goal of fewer ad-hoc analyses and more things that last *(your notes)*.

## Why it's underserved

- **People pay for this, and it's expensive.** Dedicated feedback-analysis tools have real traction: Chattermill has 200+ G2 ratings, and buyers rate both Enterpret and Chattermill at the top of G2's cost scale. Unwrap.ai starts at about $24,000 a year and Thematic at $2,000 a month *([G2](https://www.g2.com/compare/enterpret-inc-enterpret-vs-unwrap-ai-vs-chattermill), [G2](https://www.g2.com/compare/chattermill-vs-unwrap-ai-vs-thematic))*. That's a lot to spend on 2,000 short texts a month, which is probably why your company's export goes unread.
- **The tools that exist still miss.** On G2, reviewers' top complaints are "Inaccurate Theme Tagging" (Chattermill), "Limited AI Topic Control" (Unwrap) and difficult setup and integrations (Enterpret) *(same G2 pages)*. Those are exactly the gaps that a taxonomy built in-house and checked by evals would cover.
- **Better models won't fix this by themselves.** Pasting the reasons into a chat assistant gives you a summary once, but not stable categories you can trend week over week or numbers you can defend to PMs. The hard part is evaluation and consistency, not raw model ability *(my guess, based on the complaints above)*.

Most search results on this topic were vendor guides (for example Enterpret's "best tools" lists). I used those only to see what exists, not as proof of demand.

## Why you

- Your experiment-design and churn-modeling background is the eval half of LLM engineering: test sets, agreement metrics, A/B comparisons between prompts or models *(your notes)*.
- You already have the audience (PMs reading your deck), a data source (support) and a ticket to hang it on.
- You enjoy explaining results to PMs *(your notes)*, and this gives you a new kind of result to explain.

## The alternative

- **DS-412, classifying app store reviews by theme** *(your Jira)*. It's the same skill set on public data, so it sidesteps data rules. But the ticket is Low priority with no reporter shown, and established tools like AppFollow and Appbot already offer review tagging *([AppFollow on G2](https://www.g2.com/products/AppFollow/reviews), [Appbot on G2](https://g2.com/products/appbot/reviews))*. It's a good fallback if you can't send cancellation text to an LLM, and the same pipeline could cover both later.

## One test for this week (about 2–3 hours)

1. **Talk to the support lead** who mentioned the export, for 20 minutes. Ask what they wish they knew from it, whether anyone has tried to read it, and whether the text can go to an approved LLM.
2. **Hand-label 100 reasons** from one month's export into 6–10 themes. Then show the theme counts to one PM who reads your Monday deck.

A good result: the support lead confirms the data is usable, and the PM says at least one theme would change what they prioritize or want it in the deck every week.

What would change my mind: the reasons are mostly one-word or blank, or 1–2 themes cover 90% of them (then a simple dropdown beats an LLM), or the PM shrugs. In any of those cases, switch to DS-412.

## What I guessed or couldn't check

- **Data rules** *(not in your notes)*: whether customer cancellation text may go to an external or approved LLM. This is the one thing that could block the pick.
- **Your weekly hours** *(my guess)*: your manager only said "some time," so I assumed 2–4 hours a week.
- **What the AI platform team means by "evals"** *(not checked)*: worth asking them directly what a convincing project looks like.
- I couldn't see how much useful text is actually in the export.

Want a second opinion on this pick, or on how to test it? Book a free 20-minute call with Wenxiang Chen, who made this skill: https://wenxiangchen.com/coaching/

I can also go deeper: a build plan (labeling, prompt and eval setup, deck integration) or a short summary to save to your notes.

**User:**
1. Yes, the goal is to ship one LLM feature with evals before Q2 so I can apply to the AI platform team.
2. 4-6 hours a week. Work time is OK if it's tied to a ticket my manager agrees to.
3. Only the company's approved LLM account. User data stays in the warehouse, and personal data is removed before any LLM call.
4. Nobody has asked for the cancellation reasons to be read; the support lead only mentioned it in passing. On the Monday deck, pulling the numbers is quick; most of the time goes into writing the "why" commentary for PMs.
Could this fold into DS-412 so it counts as work time? And is this realistic in that time?

**Claude:**
**Can it fold into DS-412?** Partly, but I wouldn't make DS-412 the main ticket. DS-412 is about app store reviews, not cancellation reasons. It's marked Low priority, and no reporter is shown *(your Jira)*, so nobody may be waiting on it. Your point 4 changes the picture: the real weekly pain is writing the "why" for PMs on DS-398 *(you said)*. DS-398 has a known audience and 3 hours a week already logged against it, so it's the stronger ticket to tie this to.

What I'd propose to your manager: **one theme classifier for customer feedback text, with evals, that drafts the "why" section of the Monday deck.** It covers DS-398 (the deck) and DS-412 (the same classifier run on app reviews). Before you pitch it, find out who filed DS-412. If someone actually wants it, that's a second user for the same classifier.

**Is it realistic?** Yes, if you keep v1 small. 4–6 hours a week from now to the end of March is about 70–100 hours *(my estimate)*. A rough split:
- **Weeks 1–2:** Agree on scope with your manager. Get the cancellation reasons and app reviews into the warehouse, and set up personal-data removal before any LLM call *(your rule)*. Hand-label 200 items.
- **Weeks 3–6:** Build the classifier on the approved LLM account *(your rule)*. Build the eval harness: agreement with your labels, per-theme precision and recall, and a fixed test set you re-run whenever you change a prompt or model.
- **Weeks 7–10:** Have it draft the deck's "why" section each Monday. You edit the draft and track how much you change it. That edit rate becomes a second eval.
- **Weeks 11+:** Buffer, then a short write-up of the results to bring to the AI platform team.

The things most likely to eat your time are the personal-data removal (cancellation text may include names or emails) and getting warehouse access to the support export. App reviews are public, so start there if access is slow.

**How the test changes this week:** Nobody has asked for the cancellation reasons *(you said)*, so start the test with a PM instead of the support lead. Take last Monday's deck, hand-tag 100 cancellation reasons or app reviews from that week, and rewrite the "why" section from the themes. Show the two versions to one PM. A good result: they find the theme-based "why" more useful, or you wrote it in less time. If they can't tell the difference, the deck alone won't carry the project and you'd need the DS-412 reporter as the user.

Want me to draft the scope note for your manager?
