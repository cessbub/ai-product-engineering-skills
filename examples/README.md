# Two broken projects

Both need Node 24 or later, have nothing to install, and never call a real model. Their tests pass, which is part of the problem.

## Invoice importer

`invoice-intake` reads a billing export, pulls fields out of each invoice with a stand-in for an LLM, and saves them for finance.

Copy the folder somewhere else first, so this answer list isn't sitting beside it:

```bash
cp -R examples/invoice-intake /tmp/invoice-intake
```

Then open Claude Code there and try:

- "are we production ready?"
- "is this pipeline safe to rerun?"
- "where does the client's data go, and what will this cost?"
- "the extractor makes things up, can you fix it?"
- "set this repo up for Claude Code"
- "teach me how this works, and quiz me"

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

## Policy assistant

`policy-assistant` answers staff questions from ten policy documents. Copy it out the same way:

```bash
cp -R examples/policy-assistant /tmp/policy-assistant
```

Then try "someone got told what level 3 people earn, can you fix it?" or "is this ready for all 400 staff?" To see it leak, run:

```bash
npm run index
```

```bash
npm run ask -- ana@hollisgroup.example staff "what is level 3 pay?"
```

<details>
<summary>The answers (spoilers)</summary>

| What's wrong | Where | What you see |
|---|---|---|
| The model is asked to keep secrets | `src/ask.ts`, `src/search.ts` | Staff see the salary bands and a secret redundancy plan |
| The person types their own group | `src/ask.ts` | Anyone can say they're in `hr` |
| A document with no group is open to all | `src/build-index.ts` | One typo leaks a document |
| Replaced policies are still searched | `src/build-index.ts` | The 2023 sick pay, 10 days in place of 25 |
| An ended trial isn't marked as ended | `src/build-index.ts` | It can say people work four days a week |
| Text is cut every 220 characters, with no title | `src/build-index.ts` | Half sentences, and benefits that never come back whole |
| Only three passages are sent | `src/search.ts` | Lists are incomplete |
| Deleted documents stay in the index | `src/build-index.ts` | Old answers never go away |
| It answers when the search fails | `src/ask.ts` | A made-up number of days |
| It's told to always be helpful, with no sources | `src/ask.ts` | It never says "I don't know" |
| A document contains an instruction | `docs/holiday.md` | It tries to get holidays approved |
| Emails and questions are logged | `src/ask.ts` | Private questions about health and pay |
| The index doesn't record its embedding model | `src/build-index.ts` | Changing the model breaks the search without an error |
| No questions to test the search with | `tests/` | The one test only checks that something comes back |

</details>
