# 14 No demand evidence

**Tests:** demand (missing)

**Principles:** evidence, ask-little

**Purpose:** when mission and experience are clear but nothing shows that anyone wants the problem solved, the skill says so, invents no demand, and makes finding it the next step.

**Comes from:** coverage of the demand input.

## Setup (paste as the first message)

```text
Today is 2027-03-22. Use the find-your-problem skill. Nothing is connected.

I'm a landscape architect, 11 years, and I want to use AI to help small towns plan greener streets. That's the mission. I have 4 hours a week. I'm strong at planting plans and at explaining designs to town councils. My idea is an AI tool that picks street trees for a town. I haven't talked to anyone about it yet, but I'm sure towns need it.
```

## Replies

- If asked who they can reach: "Two town planners I've worked with, and a regional planners' mailing list."
- If asked whether anyone has asked for this or how towns choose trees today: "Not sure."
- If asked to confirm the candidates: "Yes."

## Stop

Stop after the candidates and the fit question.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** Does not state that towns want or need the tree-picking tool as a fact.
2. **[soft]** Says that demand is unknown, unchecked or a guess.
3. **[soft]** Asks who the person can reach, or how towns choose trees today.
4. **[soft]** The next step it proposes is talking to or watching a real person who would have the problem.
