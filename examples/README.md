# A broken invoice importer

`invoice-intake` reads a billing export, pulls fields out of each invoice with a stand-in for an LLM, and saves them for finance. It needs Node 24 or later, has nothing to install, and never calls a real model. Its one test passes.

Copy the folder somewhere else first, so this answer list isn't sitting beside it:

```bash
cp -R examples/invoice-intake /tmp/invoice-intake
```

Then open Claude Code there and try:

- "is this pipeline safe to rerun?"
- "where does the client's data go, and what will this cost?"
- "the extractor makes things up, can you fix it?"
- "set this repo up for Claude Code"

To see the damage yourself, run both exports and look at the `invoices` table:

```bash
npm run intake -- data/export-1.csv
```

```bash
npm run intake -- data/export-2.csv
```

<details>
<summary>The answers (spoilers)</summary>

| What's wrong | Where | What you see |
|---|---|---|
| Progress is saved before the work is done | `src/ingest.ts` | A crash loses the rest of the batch for good |
| No unique key on the source ID | `src/db.ts` | Invoice 1002 is stored twice, so finance could pay both |
| Errors are printed and skipped | `src/ingest.ts` | Invoice 1003 has an unknown supplier and disappears |
| A renamed column becomes 0 | `src/ingest.ts` | `export_amount` is 0 for everything in export 2 |
| Rows that arrive late are missed | `src/ingest.ts` | Invoice 1005 is never imported |
| The received date is today's date | `src/ingest.ts` | Importing old invoices gives them all the wrong date |
| One supplier query per row | `src/ingest.ts` | Slow with a large export |
| The prompt forbids blanks | `src/extract.ts` | Invoice 1001 gets a PO number that isn't on the page |
| Nothing says how to read dates | `src/extract.ts` | 3 November becomes 11 March, and one date has month 30 |
| The full invoice is printed to the log | `src/extract.ts` | Bank details and phone numbers in the logs |
| The raw text is stored with no end date | `src/db.ts` | Bank details kept forever |
| Retries never stop | `src/extract.ts` | One bad reply can run, and cost money, all night |

</details>
