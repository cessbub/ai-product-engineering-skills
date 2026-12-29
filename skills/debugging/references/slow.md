# When it's slow

Slow is a bug with a number. Get the number first, because people are usually wrong about where the time goes.

## Find where the time goes

1. Say what's slow, for whom, and how slow: "The orders page takes 6 seconds for our biggest customer."
2. Agree on what's fast enough.
3. Use realistic data. With 20 rows, everything's quick.
4. Time each part of one slow request: the database, other services, the model, your own code, sending it, and the browser drawing it.
5. Work on the biggest part only. Making a tenth of the time twice as quick saves almost nothing.

Change one thing, measure again, and keep both numbers.

## The database

Turn on the query log, load the page once, and count. Two problems cause most of it.

**The same query many times (N+1).** One query gets 50 orders. Then the code asks for each order's customer, one at a time. That's 51 trips.

```ts
const orders = await db.query("select * from orders where day = $1", [day]);
for (const order of orders) {
  order.customer = await db.query("select name from customers where id = $1", [order.customer_id]);
}
```

Ask once:

```sql
select o.id, o.total, c.name
from orders o
join customers c on c.id = o.customer_id
where o.day = $1;
```

The sign is a query count that grows with the number of rows. Put a test on that count, so it can't come back. Tools that write the SQL for you hide this well.

**A query that reads far too much.** In Postgres:

```sql
explain (analyze, buffers) select ...;
```

`analyze` really runs the query, so don't use it on one that changes data.

| You see | Usually | Try |
|---|---|---|
| A sequential scan on a big table that returns few rows | No index fits | An index on the columns you filter by, then the ones you sort by |
| Its guess of rows is far from the real number | Old statistics | `analyze` on the table |
| Rows multiply after a join, then get removed with `distinct` | A join you don't need | Remove it, or use `exists` |
| A function around a column in `where` | The index can't be used | Compare the plain column with a range |
| `offset 100000` | It reads and throws away 100,000 rows | "After this ID", in place of a page number |
| Quick alone and slow together | Locks, or too few connections | Look at what's waiting, and shorten transactions |

Each index makes saving slower, so remove ones nobody uses. Build one on a busy table without blocking it, with `create index concurrently` in Postgres. That can't run inside a transaction, and many migration tools open one by default. If it fails, it leaves a broken index behind that still slows down saving, so look for it and drop it.

## A model call

- Send less text. Most prompts carry things nobody needs.
- Ask for a shorter answer. The time grows with what it writes.
- Do steps side by side when they don't need each other.
- Reuse a fixed start of the prompt, if the provider can cache it.
- Show the answer as it arrives, or move the work to the background with a status.
- Try a smaller model, and check with evals. `ai-approach` compares them.

## Other places

- Other services one after another: call them together, with a time limit on each.
- Too much sent to the browser: smaller pictures, less code, fewer rows.
- The same answer worked out again and again: keep it for a while. Decide first how old it may be, and what makes it wrong. A cache hides a slow query and adds a new kind of bug, so fix the query first.

## What to say at the end

Before and after, on the same data: "6.1 seconds to 0.4, for the biggest customer, 40 runs." Then what you changed, and what will be slow next as it grows.
