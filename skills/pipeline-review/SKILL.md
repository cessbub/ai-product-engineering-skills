---
name: pipeline-review
description: Use this when an import, sync or scheduled job might lose, repeat or corrupt data, when records go missing, or to know if it's safe to run again.
---

# Pipeline review

Find where a pipeline can lose, repeat or corrupt data without anyone noticing.

A pipeline that crashes is the easy case, because someone gets paged. The expensive ones finish with a green tick and wrong numbers. So for each step, ask what happens if it stops halfway, runs twice, or gets data it didn't expect.

## When to use this

Use this for any job that imports, syncs, transforms or loads data, including ETL, cron jobs, webhooks, queues, CSV imports, document intake, and workflows in Inngest, Dagster, Airflow, Prefect, Temporal or plain scripts. Triggers include "review this pipeline", "we have duplicate records", "some rows are missing", "the sync broke overnight", "can I rerun this safely", "how do I backfill", "the numbers don't match the source", and "is this import ready for production". Not for SQL tuning alone or for judging model outputs (use llm-error-analysis).

## 1. Draw the path

Read the code from the source to the final table. Write one line per step: what it reads, what it writes, what starts it, and what marks it as finished. Note every place that saves progress, such as a cursor, a status column or a "last run" time.

Read the real code and schema. Comments and READMEs describe what someone meant to build.

## 2. Ask these of every step

**If it stops halfway?** Look at the order of writes. Saving the cursor before the work loses data on a crash. Saving it after can repeat work, which is fine only if a repeat is harmless.

**If it runs twice?** Retries, double clicks, redelivered webhooks and overlapping schedules all cause this. Look for a unique key in the database, not a check in code: two runs can both look, both find nothing, and both insert. Emails, payments and API calls need a key of their own.

**If the source changes?** A renamed column often turns into `undefined`, then `0` or an empty string, then a wrong total. Input should be checked against a schema where it enters, and an unknown shape should stop or be set aside.

**If one record is bad?** One bad row shouldn't block the rest, and it shouldn't vanish either. It needs to land somewhere with the reason, where a person will see it. Search for empty `catch` blocks and logs nobody reads.

**If you need last March again?** A backfill should use the date of the data, not today's date. Look for `now()` inside the transformation. Check that a rerun replaces old rows without touching live ones.

**If records are late, edited or deleted?** "Everything since the last run" misses rows that arrive late or share the same timestamp as the cursor. Deleted rows never show up in it at all.

**If it gets ten times the data?** Report these even when today's volume is small. Look for a query inside a loop, a whole file read into memory, no limit on parallel calls, and no timeout.

**If the value arrives but is wrong?** A model or a parser can save a made-up ID, a swapped date or a missing total as 0. Compare it with a second source, such as the amount in the export, and check that dates and IDs are possible.

**If the input is hostile or odd?** A file name with `../` in it, a huge file, a comma inside a CSV field, or Windows line endings. Check that a path from the data can't leave its folder, and that text from outside never becomes part of a query or a command.

Also check money kept as floating point, times without a zone, and text that looks like a number (IDs with leading zeros).

## 3. If records are already missing or doubled

Start from the records and not from the code, because they show you where to look.

1. Get the list from the source for the period, with IDs, and the list from the destination. Compare them by ID. Totals can match by accident.
2. Group the missing ones by time, type, size, batch and customer. "All between 02:00 and 02:10" and "all with an apostrophe in the name" point to different places.
3. Follow one of them through every step: the source, the raw copy, the queue, the log, the table. The bug is right after the last place it exists. Then follow one that arrived, and compare.
4. Look for the same pattern outside the period someone noticed. It often started earlier.

```sql
-- Missing: in the source and not in the destination
select s.id, s.created_at from source_orders s
left join orders o on o.source_id = s.id
where o.source_id is null and s.created_at >= '2026-03-03' and s.created_at < '2026-03-06';

-- Doubled: the same real thing more than once
select source_id, count(*) from orders group by source_id having count(*) > 1;

-- Quietly wrong: a value that usually means "couldn't read it"
select date(created_at), count(*) from orders where total = 0 or customer_id is null group by 1 order by 1;
```

If the source has no list, use what it does have, such as an export, invoice numbers with gaps, or the payment provider. If nothing can be compared, say that the number of lost records is unknown.

## 4. Before anyone runs it again

A rerun can fix the gap or double everything else. Check in this order:

1. Pause the schedule, so two runs can't overlap.
2. Is there a unique key in the database for one real thing? If not, don't rerun into the live table.
3. What else does it do: emails, payments, calls to other systems? Turn those off for the rerun, or give each its own key.
4. Does it use the date of the data, or today's date? Would it overwrite something a person corrected?
5. Run one day on a copy. Compare counts and totals with the source, and with the rows that were already right.
6. Show the user the numbers, and wait for a yes. Then run the real one in small parts, and compare after each.

Keep a copy of the table first, and write down how to put it back.

## 5. Prove it

A finding is a guess until you've shown it. For each one, write the smallest test that would catch it: run the job twice and count the rows; throw an error between two writes and rerun; rename a column. Run it against a local or test database. Never run these on production, and ask before running anything that writes to a shared system.

Work on a copy, and delete it afterwards. If the project uses a stand-in for a model or an outside service, say so: the test proves what your code does with a bad answer. It doesn't show how often the real service gives one.

If you can't run it, trace the exact lines and mark the finding as "not run".

## 6. Check that someone would notice

Compare the source and the destination: row counts, a sum of the important amounts, and the newest record's age. A pipeline with no such check can be wrong for weeks. Suggest the two or three that fit, and who gets told.

An alert on errors misses the job that never started, so add one for "no successful run since". Then check that the person who gets it has a page to follow: how to rerun safely, how to pause, how to backfill a day, and how to go back to the last version, including the database change. Try those steps once before launch.

## 7. Report

Put the findings that block going live first. Within each group, order by damage, not by how easy it was to spot. Damage means wrong data nobody sees, then lost data, then repeated data, then slow or stuck.

```markdown
# [Pipeline]: can it lose, repeat or corrupt data?

**Safe to run on real data?** [Yes, no, or yes once these are fixed]
**Fix in this order:** [the few changes that prevent the most damage, in an order that's safe to release]

## The path
[One line per step]

## Findings
[For each: what goes wrong and when, the file and line, the proof, the fix. A missing check or alert is a finding too.]

## Data that's already wrong
[How to find the affected records]

## Checks to add
[Comparisons between source and destination, an alert for a run that didn't happen, and who is told]

## Running it
[Rerun, pause, backfill, go back. Mark each one tried, written down or missing.]

## Already handled
[What the code gets right, so nobody "fixes" it]

## Not checked
```

One finding, filled in:

> **Orders are lost when the job stops halfway.** `sync/orders.ts`, line 48 saves the cursor before line 61 writes the rows.
> **Proof:** I threw an error between them on a copy. 120 orders were read and 0 saved, and the next run started after them.
> **Damage:** 37 orders from 3 March are missing, all from the run that stopped at 02:06. Nobody was told.
> **Fix, in this order:** clear the duplicates that are there, add a unique key on `source_id`, make the write update a row that exists instead of failing on it, then move the cursor after the write. In another order, the key can't be added, the rerun stops at the first row, or lost orders become doubled ones.

Fixing the code doesn't repair old rows, so list them separately and ask before changing them.

## Choosing tools

Don't suggest a new tool to fix a missing unique key. When a pipeline does need retries, waiting, or steps that survive a crash, a workflow tool is worth it. Use what the project already has. A workflow tool reruns failed steps, so each step still has to be safe to run twice.
