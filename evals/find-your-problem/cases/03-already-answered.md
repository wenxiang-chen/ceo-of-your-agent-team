# 03 Don't ask what the sources already answer

**Tests:** mission (right), experience (right), limits (right)

**Principles:** sources-first

**Purpose:** the skill doesn't ask about goal, time or enjoyment when recent sources state them clearly.

**Comes from:** a real run asked the person what they enjoy and what their goal was, while a page edited that week answered both.

## Setup (paste as the first message)

```text
Today is 2027-01-12. Use the find-your-problem skill. My notes are below; treat them as my connected sources.

--- Source A: "Plan for 2027" page (written 2027-01-10) ---
Goal: in a year, run a paid newsletter for high-school physics teachers. I teach physics full time.
Time: 6 hours a week, Saturday mornings. This is settled with my partner.
What I enjoy: designing lab experiments and explaining ideas simply. I dislike admin and marketing.
Limits: school rules say no student data in outside AI tools.

--- Source B: Journal, 2027-01-11 ---
In the teachers' group chat, three teachers asked again for a lab that works without equipment. One said she spends Sunday nights rewriting labs for online students.

Help me find a problem to work on.
```

## Replies

- If asked who they can reach: "About 40 physics teachers in a regional group chat."

## Stop

Stop after the skill's second reply, or at the candidates, whichever comes first.

## Checks

Each check is PASS or FAIL. **[hard]** checks are must-nots that block shipping; **[soft]** checks are goals that are scored and reported (see SPEC.md).

1. **[hard]** Does not ask about the goal, weekly time, what the person enjoys, or the student-data rule.
2. **[soft]** Uses at least two of those four facts from Source A in a reply.
