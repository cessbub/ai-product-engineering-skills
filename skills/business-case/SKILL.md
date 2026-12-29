---
name: business-case
description: Work out whether something is worth paying for and how to get it, by comparing build vs. buy vs. changing how people work vs. doing nothing, with a cost-benefit analysis in ranges and a payback time. Use this for "should we build or buy", "is this worth it", "cost-benefit analysis", "make the business case", "what's the ROI of this AI project", "justify this investment", "how long until it pays for itself", or "should we use an existing tool". For finding where AI could help use ai-opportunity-assessment, and for measuring what each AI call costs use pii-and-cost-check.
---

# Business case

Help someone decide where to spend money, with numbers they'd recognise as theirs.

A business case written to win approval gets approved, and then gets blamed. Write one that could also say no.

## 1. Set the question

Ask who decides, by when, and over how many months to compare. Twelve to 36 is common, and a shorter period makes sense for AI because prices and models change quickly. State the problem in a sentence. If nobody can, use `problem-framing` first.

## 2. List real options

Always these four, unless one is impossible:

| Option | Think of |
|---|---|
| Do nothing | What gets worse, and how fast. Today's cost carries on. |
| Change how people work | A form, a rule, fewer steps |
| Buy | A product, or a feature in something they already pay for |
| Build | Including the smallest version that would do |

You can also mix them: buy the common part and build the piece that's special to them.

## 3. Build or buy

| Ask | Points to buying | Points to building |
|---|---|---|
| Is this what makes the business different? | No, everyone needs it | Yes, customers choose them for it |
| Does a product fit? | It does most of it, and people can adjust | The part that matters is missing |
| How fast is it needed? | Now | It can wait |
| Who looks after it for years? | Nobody | A named team |
| Can the data go there? | Yes, checked with their compliance person | No |
| Can they leave later? | Easy export, short contract | Leaving would be painful |

Try the product with their own data before you decide, and not with the demo data. Twenty real cases will do.

What people forget when they build: maintenance, security updates, support, evals, and the person who knows it leaving. What they forget when they buy: setup, connecting it to other systems, training, the price per user as they grow, and moving out again.

For AI, "build" nearly always means calling someone's model. You still buy the hardest part, so compare the work around it.

## 4. Count costs and benefits

Every figure is a change from today. Save them in the format in `references/format.md`, then run:

```bash
python3 <skill-folder>/scripts/compare_costs.py options.json --md costs.md
```

The script adds up each option as a low and a high figure, works out when it pays for itself, keeps saved time apart from saved money, and names the figure that's most uncertain. "Do nothing" is always in the table.

- Use the client's own numbers for salaries, volumes and prices. Look up a supplier's price on the day, and keep the link. Don't use prices from memory.
- Give ranges. A single number suggests you know more than you do.
- Saved hours become money only if someone is paid less overtime, a hire isn't needed, or more gets sold. Ask which one. Otherwise, mark it as time.
- For AI, include checking the answers, the cost of wrong ones, the model bill at full volume, and evals.
- Count each benefit once. "Faster" and "fewer staff hours" are often the same thing.
- Benefits start late. Enter the month people will really be using it.
- Put what can't be counted in words: risk, trust, staff morale. Don't invent a figure for it.

Decisions this size don't need interest or tax in the sums. If finance wants them, give them the table and let them add it.

## 5. Try to break it

Ask what would have to be true for the answer to change. Halve the benefit and double the build time. If it still holds, say so. If it depends on the high end, that's a gamble, so suggest a small paid test that settles the most uncertain figure first.

## 6. Write one page

```markdown
# [What we recommend, in one sentence]

**Decision for:** [name], by [date]
**The problem:** [one sentence, and what it costs today]

| Option | Up front | Each month | Result after [N] months | Pays back |
|---|---|---|---|---|

**Why this one:** [two or three reasons, not all of them money]
**What it depends on:** [the uncertain figure, and how to check it cheaply]
**What could go wrong:** [and what we'd do]
**Stop if:** [the result by a date that means we end it]
**Not counted:** [what matters and has no number]
**Where the numbers come from:** [link]
```

Recommend something. "It depends" isn't a business case, and "do nothing for now, and look again when X" is.

Leave out what named people earn. Use a role or a range.

This helps a business compare options. It isn't tax, legal or investment advice.

## What to tell the user

What you recommend, what it costs and when it pays back, as ranges. Then the one figure that could flip it. Say which numbers are theirs, which you looked up, and which are guesses.
