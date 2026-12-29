# Reliability targets

How reliable should it be, how reliable is it, and what have you promised? People mix these three up.

| Name | What it is | Example |
|---|---|---|
| SLI, indicator | What you measure: good events out of all events | Share of answers that arrive within 8 seconds with no error |
| SLO, objective | The level you aim for, over a period | 99.5% over 30 days |
| SLA, agreement | What a contract promises, and what happens if you miss it | 99% each month, or part of the fee back |

Keep the promise lower than the aim, so you find out before the client does. An SLA is a contract, so whoever signs for the business and their lawyer decide it. Don't write one into a message to a client.

## Choose an indicator

1. Pick the journey people care about most, not a server.
2. Say what counts as good, from their side: it worked, and it was quick enough.
3. Measure as close to them as you can. A server that thinks it's fine can still be out of reach.
4. Leave out what doesn't count, such as requests with a wrong password, and write that down.

One to three for each product is plenty.

For AI features, use two. One says it answered in time. The other says the answer was right, from the sample a person checks each week. They fail separately, and the first can look perfect while the second falls.

## Choose an objective

Start from what people notice and what it does today. If it's at 99.2% and nobody complains, 99.9% may be money spent on nothing. A hundred percent is never the answer, since every extra nine costs more and leaves no room to change anything.

| Aim over 30 days | Can be down for about |
|---|---|
| 99% | 7 hours 12 minutes |
| 99.5% | 3 hours 36 minutes |
| 99.9% | 43 minutes |
| 99.99% | 4 minutes |

You can't be more reliable than something you depend on for every request. If the model provider is up 99.5% of the time, you won't reach 99.9% without a fallback.

## Spend the error budget

What's left over is a budget: at 99.5%, one request in 200 may fail. Save one line per day to a file:

```json
{"day": "2026-03-01", "good": 1990, "total": 2000}
{"day": "2026-03-02", "good": 1994, "total": 2000}
{"day": "2026-03-03", "good": 1960, "total": 2000}
```

```bash
python3 <skill-folder>/scripts/error_budget.py days.jsonl --target 99.5 --days 30
```

It shows how much of the budget is gone, how fast it's going, and when it would run out. Agree beforehand what each state means:

- Plenty left: release as usual, and try things.
- Going too fast: find out why before the next risky change.
- Gone: only fixes go out until it recovers. The owner decides, and writes down any exception.

Alert on how fast the budget is going. A short dip needs no one. A steady leak needs someone today.

With only a few requests a day, one failure can use up a whole month. Use a longer period, or read each failure by hand.
