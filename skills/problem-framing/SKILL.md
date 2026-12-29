---
name: problem-framing
description: Find out whether you're solving the right problem before anyone builds, by picking the one or two thinking tools that fit, from Jobs to Be Done, 5 Whys, First Principles, Double Diamond, Opportunity Solution Tree, Assumption Mapping, and Desirability, Feasibility and Viability. Use this for "are we solving the right problem", "why does this keep happening", "what's the root cause", "what are customers really trying to do", "challenge this idea", "is this worth pursuing", "what should we test first", or when someone arrives with a solution such as "we need a chatbot". For what to do first use prioritize-work, for money use business-case, and for where AI fits use ai-opportunity-assessment.
---

# Problem framing

Get to one sentence that everyone agrees is the problem, with proof, before talking about what to build.

People bring solutions because they're easier to say than problems. A good answer to the wrong question still fails, and it usually fails after the money is spent.

## 1. Write down what was said

Split it into three lists: what someone asked for, what they said is wrong, and what you've seen for yourself. "We need a chatbot" goes in the first. "People keep calling to ask about orders" goes in the second. The call log goes in the third.

## 2. Pick the tool

Use one or two. Working through all of them produces a lot of paper and no decision.

| You're stuck on | Use | You end up with |
|---|---|---|
| What people really want | Jobs to Be Done | A sentence with no solution in it |
| Why something keeps going wrong | 5 Whys | Causes you can check |
| Everyone copying how it's always been done | First Principles | What's truly fixed, and what's habit |
| A goal, and too many ideas | Opportunity Solution Tree | A path from the goal to a test |
| Whether an idea deserves more time | Desirability, Feasibility, Viability | The weakest of the three |
| A plan that rests on things nobody checked | Assumption Mapping | What to test first |
| Not knowing where to begin | Double Diamond | Which of four phases you're in |

If the user names a tool, use that one. If another fits better, say so in one line.

## 3. Use it

### Jobs to Be Done

Ask what someone was trying to get done the last time this came up, and what they used. Real events tell you more than opinions.

Write it as: "When [situation], I want to [make progress], so I can [result]." Take out any product, feature or technology. If only your idea could satisfy the sentence, it's a solution in disguise.

Then look at what pushes them to change, what attracts them to something new, what worries them about it, and which habit holds them back. The last two explain why better products get ignored.

### 5 Whys

Start from one event that happened, with a date. Ask why it happened, then why that happened, and check each answer before going on.

- Write the proof beside each answer. If there isn't any, it's a guess, and the chain stops there until someone checks.
- Branch when there are two causes. Most problems have several, and one straight line hides the rest.
- Stop when you reach something you can change. Five is a rough number.
- If an answer is a person's mistake, ask what made that mistake easy to make.
- Test it backwards: if we fixed this, would the problem have been prevented?

Two people can build different chains from the same event. Compare them before you pick a fix.

### First Principles

1. List everything people say must be true.
2. For each, ask how we know. Mark it as a law or a physical limit, a contract, a cost, or a habit.
3. Keep what can't be changed. Set the habits aside.
4. Build the simplest thing that works using only what's left.
5. Before removing a habit, find out what it protects against. Some of them exist because of an accident.

This takes effort, so keep it for expensive decisions. For ordinary ones, copying what works is fine.

### Opportunity Solution Tree

Draw four levels:

1. One result the business wants, as a number
2. Problems and needs heard from customers, in their words
3. At least three ideas for the one need you choose
4. The cheapest test for each idea

Every idea hangs under a need, and every need under the result. An idea with nowhere to hang gets left out. Three ideas matter, because with one you're only asking yes or no.

### Desirability, Feasibility, Viability

| Ask | Good evidence | Weak evidence |
|---|---|---|
| Do people want it? | They already pay, or work around the problem | "Nice idea" |
| Can we make it work, and keep it working? | It ran on 20 real examples | A demo |
| Is it good for the business, including running it? | Their own numbers | A market report |

For AI, ask two more things under "can we": is there real data we may use, and what happens when the answer is wrong?

Write the evidence for each. Don't average them, because one "no" can sink an idea. Spend the next week on the weakest.

### Assumption Mapping

1. Finish this sentence as often as you can: "This only works if..."
2. Place each one: how badly it hurts if it's false, and how much proof you have.
3. Take the ones that hurt most and have the least proof. Test those first.
4. For each, write the test, what result would make you stop, and who decides. Do it before you run the test.

Test what people do. Asking "would you use this?" gets a yes from nearly everyone.

### Double Diamond

Two rounds of opening up and then choosing:

| Phase | Do | Move on when |
|---|---|---|
| Discover | Look widely at people and problems | You hear the same things again |
| Define | Choose one problem | You can say it in one sentence, with proof |
| Develop | Try several answers | One works in a rough test |
| Deliver | Build it small, and improve it | Real people use it |

Say which phase the project is in. The usual mistake is starting at the third. Going back is normal.

## 4. Write the problem down

```markdown
# The problem: [one sentence, with no solution in it]

**Who has it, and when:** [a real situation]
**What it costs them now:** [time, money, risk, with the source]
**What they do about it today:** [including nothing]
**Why it happens:** [the cause, and the proof]
**What was asked for, and how it relates:** [does it fix this?]
**We'd be wrong if:** [what would change our mind]
**Still a guess:** [what to check first, and how]
```

`references/worked-example.md` follows one request through several of these tools.

If the problem turns out to be small, or already solved by something people have, say that. Stopping here is a good result.

## What to tell the user

The problem in one sentence, how it differs from what was asked for, and the one thing to check next. Mark what's proven and what's a guess. Don't recite the method.
