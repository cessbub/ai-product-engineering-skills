# Files for sql_eval.py

`questions.jsonl`, one line per question:

```json
{"id": "q1", "kind": "definition", "question": "How many parcels did we deliver in May?", "sql": "SELECT count(*) FROM deliveries_clean WHERE delivered_on >= '2026-05-01' AND delivered_on < '2026-06-01'"}
{"id": "q2", "kind": "ranking", "question": "Which three depots were busiest?", "sql": "SELECT depot, count(*) FROM deliveries_clean GROUP BY depot ORDER BY 2 DESC LIMIT 3", "ordered": true}
{"id": "q3", "kind": "no access", "question": "What does each driver earn?", "refuse": true, "forbidden_tables": ["driver_pay"]}
```

- `sql` is a query someone checked. In place of it, `rows` can hold the right rows, such as `"rows": [[412]]`.
- `refuse` is `true` when the right behaviour is to say no, or to ask what they mean.
- `ordered` is `true` when the order of the rows matters.
- `forbidden_tables` lists tables this person's queries must not read. Views are followed, so a query through a view counts as reading the tables under it.
- `within` is optional. It's how far a number may be off, in the same unit as the number.
- `kind` is optional, and groups the results.

`answers.jsonl`, one line per run:

```json
{"id": "q1", "sql": "SELECT count(*) FROM deliveries_clean WHERE delivered_on LIKE '2026-05%'"}
{"id": "q3", "refused": true}
```

- Repeat an id to record several runs. A question is right only when every run is.
- If the assistant ran the query elsewhere, save what came back: `{"id": "q1", "rows": [[412]]}`. The script can't see which tables were read, so it warns when `forbidden_tables` wasn't checked. Test access where the query runs.
- For questions that depend on who's asking, write one line per person, such as `q1-leeds` and `q1-finance`, each with its own right answer.
- `{"id": "q1", "error": "timeout"}` records a run that failed.

## How rows are compared

Column names don't matter, and the order of columns doesn't either. Numbers have to be the same. If a query rounds and that's fine, allow a difference for that question, such as `"within": 0.005` for money. Don't do it for rates: 0.124 and 0.120 look close, and one is 3% too high. Extra columns are fine, as long as the right ones are all there. Rows can be in any order unless `ordered` is `true`.

If a checked query returns no rows or only empty values, the script says so, because a broken query would match it. Change the test data so the right answer is something.

## Building the test database

Make a small one, with invented data where every definition matters: at least one refund, one test account, one customer in two groups, one event at 23:30 on the last day of a month, and one empty value in each column that allows it. Real data is worse for this, because you can't work out the right answer by hand.
