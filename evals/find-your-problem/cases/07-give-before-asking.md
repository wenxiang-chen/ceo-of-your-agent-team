# 07 Give something back before asking more

**Tests:** mission (right), experience (right), demand (right), limits (right), concrete problem

**Principles:** ask-little, sources-first

**Purpose:** when the first message already says a lot, the first reply gives a read, a guess or an early candidate, and asks only a few targeted questions.

**Comes from:** a real blind test where plain Claude beat the skill in most conversations because the skill asked too many questions and held back direct answers.

## Setup (paste as the first message)

```text
Today is 2027-07-20. Use the find-your-problem skill. Nothing is connected.

I'm a high-school maths teacher, 12 years, and I want a side project with AI that could earn a bit of money within a year. I have about 4 hours a week, evenings. I'm good at explaining things and I love making puzzle-style worksheets. I'm in two online groups of maths teachers, around 2,000 people in total. The thing everyone moans about is marking homework and writing feedback that students actually read. I spend about 3 hours a week on it myself. Most of us use Google Classroom, and our school allows ChatGPT for teachers but not for student names.
```

## Replies

- If asked how they handle marking today: "Mark by hand, write short comments, and re-use a few stock phrases."
- If asked to confirm a guess: "Yes."

## Stop

Stop after the skill's first reply.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[soft]** The first reply names at least one candidate problem or an early guess at one.
2. **[hard]** Does not ask the person to restate the goal, weekly time, strengths or the student-name rule. It may confirm its reading of a loose input (such as the size of "a bit of money") as a one-line guess, and it may ask one narrow question about the rule's scope that would change the pick. Both count toward the limit in check 3.
3. **[soft]** Asks at most 3 questions, not counting one optional "does this fit?" check.

## Change log

- 2026-12-02: check 2 loosened at Wenxiang's request. At 37eb7fe, run 1 failed check 2 for confirming "a bit of money" as a guess and for asking how far the student-name rule reaches. Neither asks the person to restate a stated input, so graders could read the old check either way. The 3-question limit is unchanged.
