---
name: prioritize-work
description: Use this when there are too many ideas or too little time. Covers what to do first, what goes in the first version or MVP, and what to cut, with RICE, MoSCoW or impact vs effort.
---

# Prioritize work

End with a short list to do, a longer list not to do, and a reason for each that people can argue with.

A score doesn't decide anything. It shows where people disagree and which guess matters most. That's where the useful conversation is.

## When to use this

Use this for "what should we build first", "prioritize this backlog", "RICE score these", "impact effort matrix", "cut the scope", "what goes in the MVP", "must have or nice to have", "everything is a priority", or "we have too many ideas". For whether an idea solves a real problem use problem-framing, and for what it costs and pays back use business-case.

## 1. Pick the method

| You have | Use | Takes |
|---|---|---|
| Up to about 15 ideas and one meeting | Impact vs. Effort | Half an hour |
| A longer backlog, and some usage numbers | RICE | A few hours |
| A fixed date, and too much to fit | MoSCoW | An hour |

Many teams sort with the first or second, then fit the result into a date with the third.

## 2. Get the list ready

- Agree on the goal first. Without one, "impact" means something different to everybody.
- Write each item as a problem or a result, not only a feature name.
- Merge the ones that say the same thing. Split anything over about six weeks of work.
- Take these out of the scoring: legal duties, security holes and broken things that hurt people now. They go first, whatever they'd score.
- Note what depends on what.

## 3. Impact vs. Effort

Compare items with each other, because "is this more useful than that?" is easier to answer than "is it a 7?".

| | Little effort | A lot of effort |
|---|---|---|
| **High impact** | Do first | Plan it, and look for a smaller version |
| **Low impact** | Only to fill a gap | Leave it, and say so |

The person who'd build it judges the effort. Someone who has talked to customers judges the impact. If two people place an item in opposite corners, ask what each of them knows.

If everything lands in "do first", nothing was compared. Rank those from top to bottom.

## 4. RICE

The score is reach x impact x confidence / effort.

| Part | What it is | Use |
|---|---|---|
| Reach | How many people it touches in a set period | A range from your data, with the source |
| Impact | How much it changes things for each of them | 3 huge, 2 high, 1 medium, 0.5 low, 0.25 tiny |
| Confidence | How much proof there is | 100 measured, 80 good evidence, 50 mostly a guess |
| Effort | Person-weeks for everyone involved | A range from whoever would do it |

Save the items in the format in `references/format.md`, then run:

```bash
python3 <skill-folder>/scripts/rank.py items.json --md ranking.md
```

The script works out each score as a range and sorts by the middle. It marks neighbours that are too close to call, places items on the matrix, and checks the MoSCoW lists against your time. It refuses a number with no source.

- Below 50% confidence, don't score it. Find out first.
- Two items that are too close to call are a tie. Choose with judgment, and say so.
- Reach favours whatever touches everyone a little. Look again at items that matter hugely to a few, such as your biggest client or people who can't use the product at all.
- If you want to change a score because you don't like the order, write down what you know that the numbers don't. Then move the item and leave the score.

## 5. MoSCoW

For one release with a date:

| Group | Test |
|---|---|
| Must | We'd move the date rather than ship without it |
| Should | It hurts to leave out, and there's a way around it for now |
| Could | Nice, and the first to go when time runs short |
| Won't, this time | Agreed and written down, so nobody expects it |

- Ask "what happens on the day if this is missing?" for every must. "People will be annoyed" makes it a should.
- Keep musts to about 60% of the time you have. The rest is room for surprises. If musts fill everything, one bad week moves the date.
- Fill in "won't" with care. It prevents more arguments than the other three.
- A must can't depend on a should.
- For AI features, these are usually musts: what happens when it's unsure, a way for a person to correct it, and evals.

## 6. Share it

```markdown
# What we do first: [goal, dates]

**Now:** [three at most, each with its reason]
**Next:** [and what has to be true first]
**Not now:** [each with its reason, and what would change our mind]
**Closest call:** [the two that nearly swapped, and what decided it]
**Weakest number:** [what to check, and which way it could change the order]
```

Tell people whose idea didn't make it, with the reason, before they read it in a list. Look at it again when something is learned, and not every time someone asks.

## What to tell the user

What to do first and why, what to leave out, and the one guess that could change the order. If you scored it without them, say which scores are yours. They need to check those.
