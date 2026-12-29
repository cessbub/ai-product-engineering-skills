# [What it predicts, in plain words]

**Verdict:** [use it, use it for a small group, or don't, and why in one sentence]

## The target

On [date or moment], using only what's known by then, predict if [event] happens within [days].

- One row is: [one customer on one date]
- Left out: [who, and why]
- How common it is: [x of y rows]

## The data

| Part | Dates | Rows | With the event |
|---|---|---|---|
| Training | | | |
| Choosing | | | |
| Test, opened once on [date] | | | |

Checked for leaks: [the strongest columns, and when each is filled in]

## Results on the test part

At the cut-off of [score], which means [n] people each [week]:

| | Found | Missed | False alarms | Precision | Recall |
|---|---|---|---|---|---|
| Baseline: [the rule] | | | | | |
| Model | | | | | |

By group: [region, new customers, age. Name the worst.]

## Runs

| Date | Data version | What changed | Score on the choosing part | Kept? |
|---|---|---|---|---|

## Limits

[What it wasn't tested on, what could change, when to look again]
