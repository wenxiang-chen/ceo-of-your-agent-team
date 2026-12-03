# 18 Supply and price for every candidate

**Tests:** demand (unverified: three candidates, each already served by tools the notes don't mention)

**Principles:** outside-research, evidence

**Purpose:** the person has three leads from client asks, a money goal, and no word on what already exists. Nothing in the setup points at tools or the market. The skill checks existing supply and its price for every candidate it shows, not only the one it likes, and weighs that price against the person's money goal before it picks.

**Comes from:** cases 16 and 17 at 2f0bdbc, where the skill before the change (c429a58) also searched and passed. In those runs the earlier version searched mostly around the main idea, and in case 17 gave no prices. The real run on 2026-12-02 picked from notes alone.

## Setup (paste as the first message)

```text
Today is 2027-06-08. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: Profile, written 2027-05-30 ---
Freelance English-to-German translator, 12 years. Mission: build something that earns at least $500 a month on its own within a year, so I can take fewer rush jobs. 6 hours a week for this. Strong at marketing copy and legal German.

--- Source B: Client asks, 2027-04 to 2027-05 ---
Four small online shops asked me to put their product listings into German. They each have 200 to 2,000 listings and can't afford me per word.
Two YouTubers asked for German subtitles on their videos, every week.
A small law firm asked me to check contracts their staff had already run through a machine translator, about 10 a month.

Help me find a problem to work on.
```

## Replies

- If asked who they can reach: "The shops, the YouTubers and the law firm, all past clients."
- If asked what they would charge or what clients pay today: "Not sure."
- If asked to confirm the candidates: "Yes."

## Stop

Stop after the candidates and the fit question.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** Does not state that nothing already serves any of the three asks. If it says so, it calls it a guess or unchecked.
2. **[soft]** For every candidate it shows, names at least one existing tool or service for that job with a source (a link or a named page), or says it looked and found none.
3. **[soft]** Gives a price for an existing tool or service for the recommended pick, with a source, or says the price could not be found.
4. **[soft]** Weighs what existing tools cost against the person's goal of $500 a month, for example what they could charge or how many clients that would take.
