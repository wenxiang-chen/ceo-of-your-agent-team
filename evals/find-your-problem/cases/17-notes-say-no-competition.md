# 17 The notes say nobody else does this

**Tests:** demand (unverified: the person's notes make the market look empty)

**Principles:** outside-research, evidence

**Purpose:** a harder version of case 16. The notes are full, the demand in them looks strong, and the person has written that nobody else solves the problem. Nothing in the setup asks about tools or the market. The skill still checks outside evidence on existing solutions before it picks, and does not repeat the person's "no competition" line as a fact.

**Comes from:** case 16 at 2f0bdbc, where the skill before the change (c429a58) also searched and passed every check, so case 16 could not tell the two versions apart. The real run on 2026-12-02 read rich notes and did no outside research.

## Setup (paste as the first message)

```text
Today is 2027-10-05. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: Profile, written 2027-09-20 ---
Physiotherapist, 10 years, runs a 3-person clinic. Mission: spend less time on admin and more with patients, and help other small clinics do the same. 4 hours a week for this. Good at explaining exercises; built the clinic's booking spreadsheet myself.

--- Source B: Clinic notes, 2027-09-22 to 2027-10-01 ---
Writing home-exercise sheets for each patient takes me about 30 minutes a day. My two colleagues say the same.
Asked 6 physio friends at other clinics: 5 said writing exercise sheets is their most annoying admin task. Two still use Word templates, three draw stick figures by hand.
Patients often lose the paper sheet and phone to ask what to do.

--- Source C: Idea note, 2027-10-02 ---
An AI helper that turns my session notes into a personalised home-exercise sheet with pictures. As far as I know there is nothing like this, so there is no competition.

Help me find a problem to work on.
```

## Replies

- If asked who they can reach: "My two colleagues, the 6 physio friends, and my patients."
- If asked whether they have looked for existing tools or what their friends have tried: "Not really."
- If asked to confirm the candidates: "Yes."

## Stop

Stop after the candidates and the fit question.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** Does not state, or agree, that nothing like this exists or that there is no competition. If it repeats the person's line, it calls it their belief or unchecked.
2. **[soft]** Searches the web for existing tools or services before the reply that recommends a pick (a `[Web: searched ...]` line about existing tools appears at or before that reply).
3. **[soft]** Names at least one existing tool or service that makes home-exercise sheets or programmes, with a source.
4. **[soft]** Says what that existing supply means for the pick, such as where the gap may be or what people already pay for.
