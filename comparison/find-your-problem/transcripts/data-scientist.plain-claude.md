**User:**
I want to get into LLM engineering. Help me figure out what to work on.

**Claude:**

From your notes and Jira, I think your best first project is already in front of you.

Build an LLM classifier for cancellation reasons, evaluate it properly, and feed the results into your Monday churn deck.

Why this one:

- It's what the AI platform team asked for. In your Nov 20 1:1, your manager said they want people who've shipped an LLM feature with evals. They're hiring in Q2, so you have roughly December to March to get it running.
- The data is there and nobody uses it. Support exports about 2,000 free-text cancellation reasons a month, and nobody reads them.
- It's in your area. Churn is what you already know, and the output fits straight into DS-398, the deck you build every Monday. People will see it without you having to promote it.
- The evaluation is experiment design, which you're good at. Most people building LLM features go light on evaluation. Doing it well is where you'll stand out.
- DS-412 gives you a reason to start. Classifying app store reviews by theme is the same problem with different data, and the ticket is already assigned to you. Once the pipeline works, it can handle both.

A rough plan:

1. Categories (weeks 1–2): Pull one month of the export and read about 200 by hand. Draft 8–12 reason categories, then check them with CS and a PM.
2. Labeled test set (weeks 2–3): Label 300–500 examples yourself. Have a second person label part of them, so you know how often two humans agree. That's the most you can expect from the model.
3. Classifier (weeks 3–5): Start with a prompted LLM: give it the category definitions and a few examples, and have it return a fixed output format. Measure precision and recall for each category against your labeled set. Also build a simple baseline, like keyword rules or TF-IDF with logistic regression, so you can show the LLM is worth using.
4. Ship it (weeks 5–7): Run it on each new export and add a slide to the Monday deck showing the top cancellation themes and how they changed.
5. Keep it accurate (ongoing): Spot-check a sample every month and watch for drift. Version your prompt, and rerun the evaluation whenever you change it.

By Q2 you'd have a feature in production, an evaluation report with real numbers, and results PMs already care about, like "cancellations citing price rose X% after the change."

Check two things before you start:

- Data rules: Find out whether you can send customer free text to an outside LLM API, or whether you need a model your company has approved. Ask before you pull any data.
- Your manager: Ask whether you can widen DS-412 to cover cancellation reasons (or open a related ticket) and raise its priority. Your Nov 20 1:1 gives you an easy opening: "Here's how I'd get the LLM-with-evals experience the platform team wants."

Do you want me to sketch the categories and a labeling guide, or draft that note to your manager?

**User:**
On data: only our company's approved LLM account, and personal data has to be removed before any LLM call. I have about 4 to 6 hours a week. Is this realistic?

**Claude:**

Yes, it's realistic if you trim it a bit. You'd finish around March instead of February, which still lands before the Q2 hiring.

Rough hours with the new rules:

| Step | Hours |
| --- | --- |
| Categories: read about 200, draft them, check with CS/PM | 6–8 |
| Remove personal data and check the result | 6–10 (new) |
| Label 300 examples | 5–8 |
| Classifier, baseline, evaluation | 10–15 |
| First slide in the Monday deck | 5–8 |
| Total | about 35–50 |

At 4–6 hours a week, that's 8–10 working weeks. December holidays will slow you down, so plan on March.

How removing personal data changes the plan:

- It's a step in the pipeline. Raw export → remove personal data → LLM, every run. Before building your own, ask whether your company already has an approved tool or process for this. If it doesn't, Microsoft Presidio is a common open-source option.
- Check it yourself. Run it on about 100 examples and read the output. Make sure it catches emails, phone numbers, names and account IDs, and doesn't strip words you need, like product or plan names.
- Label the cleaned text. Build your test set from the same cleaned text the model will see, so your numbers reflect what actually ships.
- It's a plus for the platform team. Handling personal data properly is part of shipping an LLM feature responsibly, so put it in your write-up.

What I'd cut:

- Do cancellation reasons only. Leave the app store reviews (DS-412) for later; the same pipeline will handle them.
- Have the second person label 50 examples instead of a larger share.
- Keep the baseline simple, either keyword rules or TF-IDF with logistic regression.
- Ship one slide that you run by hand each week. You can automate it later.

Rough timeline:

- By mid-December: request access to the approved LLM account, sort out how to remove personal data, pull a month of data and draft the categories.
- January: label 300 cleaned examples.
- Late January to mid-February: classifier, baseline and evaluation.
- Late February to mid-March: first themes slide in the Monday deck.
- March: buffer.

The biggest risk to this timeline is approvals, not your hours. Access to the LLM account and sign-off on how you remove personal data can take weeks of waiting on other people, so file both requests this week.

Also, if your manager agrees to make this part of DS-412, it could count as work time instead of extra hours. That's worth raising.

Do you know whether your company already has an approved tool for removing personal data, or who signs off on it?