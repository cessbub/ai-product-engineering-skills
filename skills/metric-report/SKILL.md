---
name: metric-report
description: Use this to answer a business question with a number from data, such as active users last week or why signups dropped, with checked SQL, one chart and a short report.
---

# Metric report

Go from "how are we doing?" to one number, one chart and what to do about it.

A wrong number looks exactly like a right one. Most of the work is making sure it counts what the person thinks it counts.

## When to use this

Use this for "last week's active users", "show me the DAU trend", "why did signups drop", "pull the numbers for Monday", "which table has orders", "make a chart of revenue by month", "check this query", or a weekly metrics report. For building a feature where other people ask the database questions use data-question-assistant, and for data that's lost or doubled on the way in use pipeline-review.

## 1. Agree on the question

Write it as one sentence with no loose words: "People who opened the app at least once, for each day, 1 to 14 March, Manila time, without staff accounts".

Check these, because they change the answer most: what counts, who's left out, which time zone, when a week starts, and whether today is finished. Use the team's definition if there's one written down. If there isn't, choose the most ordinary one, say so at the top of the report, and carry on.

Ask what they'll do with the answer. It tells you how exact it has to be.

## 2. Find the table

Look in this order: the team's definitions or data catalogue, a dashboard people already trust, models or views built for reporting, then the raw tables.

For each candidate, read the columns and a few rows, then check:

- What's one row? One person, one visit, or one person for each day?
- How fresh is it? Look at the newest record and at whether last night's job finished.
- Does it cover the whole period, or did it start halfway through?
- Who owns it?

If two tables could answer it, run both and explain the difference. Don't quietly pick one.

## 3. Write the query

Use an account that can only read. Set a time limit, and start with one day before running a year. On a service that charges for each query, look at the estimate first.

- Name the columns. Filter on dates with a start and an "up to but not including" end.
- Joining to a table with several matches repeats rows and inflates sums. Count the rows before and after every join.
- `COUNT(DISTINCT ...)` for people. Daily numbers of people can't be added up to a weekly one.
- Days with nothing disappear from the result. Join to a list of dates so they show as zero.
- Dividing whole numbers can cut off the decimals, and dividing by zero fails.
- `NOT IN` with an empty value in the list returns nothing.

## 4. Try to prove it wrong

Do at least three before you share it:

1. Compare it with a number people already trust, such as a dashboard or a bank total.
2. Pick one person or one day and count by hand.
3. Add the parts and see if they make the whole.
4. Ask whether the size makes sense against the number of customers.
5. Look at the biggest and smallest values.

If it doesn't match, find the reason. A small difference with a known cause is fine to report, and one without a cause isn't.

## 5. Explain a change carefully

When a number moved, rule out the dull reasons first: missing data, a changed definition, a holiday, an unfinished day, a tracking change in a release. Then split it by place, device, plan and new or returning people, to see where it moved.

Compare with the same weekday, and with how much it normally moves. Two things that happened together aren't a cause. Say "started the day after the release", then name what would settle it.

With small numbers, show the counts and not only percentages. "Up 50%" can be two people becoming three.

## 6. Draw one chart

Use a line for time, bars for comparing, and a plain number when there's only one. Put the finding in the title: "Active users fell after 9 March". Start bars at zero, label the units, mark an unfinished day, and avoid two different scales on one chart.

## 7. Write it up

```markdown
# [The answer in one sentence, with the number]

[Chart]

**What it counts:** [definition, dates, time zone, who's left out]
**What changed:** [where it moved, and by how much]
**Likely reason:** [what supports it, and what doesn't]
**Next:** [one decision or one check]
**Checked against:** [what you compared it with, and the result]

[The query, or a link to it]
```

Leave out names and personal details, and groups so small that you can tell who's in them. Save the query beside the report, so next week's number is counted the same way.

If they'll want it every week, suggest a scheduled job or a dashboard, with an alert for when the data doesn't arrive.

## What to tell the user

The number and what it means, in the first sentence. Then how sure you are and why, and the one thing that could change it. If you couldn't run the query, say that first and give no number.
