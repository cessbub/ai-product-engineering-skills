---
name: product-metrics
description: Use this to choose what to measure for a product or launch. Covers a North Star metric, funnels, activation, retention, AARRR and HEART.
---

# Product metrics

Choose a few numbers that would make you change your mind.

A dashboard with forty charts feels like knowledge. If no number on it would change what you do on Monday, it isn't measuring anything useful.

## When to use this

Use this for "what should we measure", "pick a north star metric", "set up our funnel", "where do people drop off", "how do we know the launch worked", "measure the user experience", "define activation", or "success metrics for this feature". For getting an actual number from data use metric-report, and for alerts on a live system use production-watch.

## 1. Start from the decision

Ask what the numbers will help decide, who looks at them, and how often. Then pick:

| Question | Use |
|---|---|
| Is the whole product giving people value? | North Star |
| Where do we lose people? | AARRR |
| Is this feature good to use? | HEART |
| Did this one launch work? | One line from HEART, plus a warning number |

A new product with ten users needs none of these yet. Talk to all ten.

## 2. North Star

One number that goes up only when customers get what they came for.

Test each candidate:

- Does it count value received, and not activity? "Invoices approved without a correction" passes. "Time in the app" fails, since a confusing app scores well.
- Could it rise while customers get less? If so, find another, or guard it.
- Does it move within weeks, so you can learn from it?
- Can everyone on the team say it in one sentence?

Revenue is a poor choice, because it arrives late and can rise while people are unhappy. Track it beside the North Star.

Then add three to five numbers a team can move directly, that you believe push the main one. Write each as a belief: "If more people import their first file on day one, more invoices get approved." Check it against the data later. Drop the ones that turn out not to matter.

## 3. AARRR

Five moments in a customer's life. Define each as something a person did, with a time limit:

| Moment | Question | Example definition |
|---|---|---|
| Acquisition | Do the right people arrive? | Opened an account |
| Activation | Do they reach the first useful moment? | Approved one invoice within 7 days |
| Retention | Do they come back? | Approved one in week 4 |
| Referral | Do they bring others? | A colleague they invited became active |
| Revenue | Do they pay? | Paid for a second month |

- Follow one group of people who joined in the same week through all five. Comparing this week's sign-ups with this week's payments mixes different people.
- Set the retention period by how often people need the product. A tax tool is fine once a year.
- Fix retention before spending on acquisition. Otherwise you pay to fill something that leaks.
- For software sold to companies, count companies as well as people. The one who pays often isn't the one who uses it.
- Put the counts beside the percentages. "50% activated" can be two people out of four.

The biggest drop isn't always the one to fix. Some people should leave early. Look at who's leaving and why, by talking to a few.

## 4. HEART

For one feature or journey. Choose two or three of the five, and leave the rest out.

| Part | About | Example signal |
|---|---|---|
| Happiness | How people feel about it | A one-question survey after the task |
| Engagement | How much they choose to use it | Reports opened per week, per person |
| Adoption | Who starts | Share of accounts that tried it in 30 days |
| Retention | Who keeps going | Still using it 4 weeks later |
| Task success | Whether they can do it | Finished without help, time taken, errors |

Work from left to right: the goal in words, what people would do if you reached it, then the number. Starting from the numbers you already have gives you whatever was easy to record.

Engagement misleads most with internal tools. Someone who has to use it will, however bad it is. Use task success there.

## 5. For AI features

Use counts for almost nothing, because a wrong answer counts as use. Add:

- Accepted as it was, accepted after changes, and thrown away
- Right answers in a sample that a person checks each week
- How often it said it didn't know, and whether that was right
- Cost for each useful result, not for each call

## 6. Write each one down

```markdown
## [Name]

**Counts:** [who did what, within what time, who's left out]
**Shows:** [the value or decision it stands for]
**Today:** [value, date, source, or "not measured yet"]
**Aim:** [value by date, and why that much]
**Warning number:** [what gets worse if we cheat]
**If it moves:** [up, we do this. Down, we do that.]
**Owner:** [name], looks at it every [week]
```

Get today's value before anything ships. Without it nobody can say later whether it worked. Don't invent a target or use an "industry average" you can't source. "Measure for two weeks, then set one" is a fine answer.

Every number people are rewarded for gets gamed, often without meaning to. That's what the warning number is for: speed next to errors, sign-ups next to people still there a month later.

Save them to `docs/product/metrics.md`, or where the project keeps its docs, so `metric-report` can use the same definitions.

## 7. Make it measurable

A metric is a wish until something records it. For each one, list the events it needs:

| Event | Fires when | Details sent with it | Sent from | Feeds |
|---|---|---|---|---|
| [thing_happened] | [the exact moment] | [IDs and versions] | [app or server] | [which metric] |

- Name events the same way every time, such as thing then past verb: `invoice_approved`.
- Fire on what really happened and not on the tap. If the server has to agree, send it from the server.
- Give each event the ID of the thing, so one sent twice is counted once.
- Send no names, messages or amounts, unless the metric can't work without them.
- Look at the database first. If it already holds the answer, such as orders by day, you may not need an event at all.

Test each event on the test version before launch: do it once, do it twice, fail halfway, go offline. Then compare the events with the real records. They'll rarely match exactly, so decide how far apart is fine, and find the reason for more.

If nothing is recorded yet and the launch is close, take the main metric and its warning number only. Two that work beat ten that are half there.

`references/worked-example.md` goes from a decision to metrics, events, a test and a verdict.

## 8. Judge a launch

Write this down before launch, because afterwards everyone finds a number that went up:

- The date you'll look, and the smallest number of people or uses that counts. For a share, 100 gives you the answer within about 10 points, and 400 within about 5. Pick the size where that wouldn't change your decision. Under it, report what happened and talk to people, and give no verdict.
- The line for keep, for change and for stop.
- What you'd see if the warning number got worse.

Compare with today's value, or with people who didn't get it. If a holiday, a sale or a price change happened at the same time, say so. For a real test with two groups, work out the size you need before you start.

Collect only what these numbers need. Tracking everything people do has a privacy cost, so check with `pii-and-cost-check`.

## What to tell the user

The one number to look at first, what it is today, and what they'd do if it dropped. Then the others, five at most. Say which can't be measured yet and what it would take.
