---
name: pii-and-cost-check
description: Use this before an AI feature handles real people's data. Covers what personal data is stored, logged or sent where, GDPR questions, and what each AI run costs.
---

# Personal data and cost check

Answer two questions a client will ask before trusting you with real data: where does it go, and what will it cost?

They belong together because one habit causes both problems. Sending the whole document to the model, logging the whole prompt and rerunning everything each hour is a leak and a bill.

## When to use this

Use this when someone is about to go live, connect real customer documents, answer a client's security or compliance questions, or explain a cloud or LLM bill. Triggers include "is this safe for real data", "what do we log", "do we store personal data", "where does the client's data go", "how much will this cost per month", "why is our AI bill so high", "GDPR", "data privacy act", "HIPAA", and "can we send this to the model". Gives engineering findings, not legal advice. For a wider security review of auth, injection and dependencies, use a dedicated security skill as well.

## Part 1: follow the personal data

### Map it

List what personal data comes in, including what nobody asked for. A payslip read for income also has a national ID number, an address and a bank account.

Then trace each kind through the code, and fill in this table from what the code does:

| Place | What to look for |
|---|---|
| Model provider | What's sent, which region, how long it's kept, what the contract says |
| Logs and error tools | Prompts, outputs, request bodies, stack traces with data in them |
| AI tracing tools | Full prompts are often stored by default |
| Database and files | Raw documents, extracted text, old versions, backups |
| Caches and queues | Whole documents inside job payloads |
| Evals and test files | Real records copied in as examples |
| Analytics and URLs | Names, emails or IDs in events and links |
| Git | Real samples, exports, logs or databases that were committed, or that `.gitignore` doesn't cover |
| People | Who on the team can open real documents |

Look up provider terms on their current page and link it. Never state a retention period or region from memory.

### Scan for leaks

```bash
python3 <skill-folder>/scripts/scan_pii.py path/to/project path/to/job-output.log
```

If the project has no logs yet, run the job once on made-up data, save what it prints to a file, and scan that too. The script reads text files and SQLite databases. For any other database, export a sample first. It exits with 1 when it finds something, so it can be used in CI.

It looks for emails, phone numbers, card numbers, bank accounts and common national IDs, and prints them masked. It finds patterns only, so it misses names, addresses, health details and your client's own customer numbers. A clean scan doesn't prove there's no personal data. Don't paste real matches into your report.

### Check the doors

- Keys and passwords: search the code, config, logs and git history. A key that was ever committed has to be replaced, because deleting it leaves it in the history.
- Who can call it: every server route checks who's asking and that the record is theirs. Try it with another user's ID.
- What reaches the browser: view the page source and network calls for keys, full records and hidden fields.
- If something leaks: who is told, how access is cut, and how you'd find out what was taken.

For a scheduled job with no web address, ask who can open the server, database, input folder and logs.

For anything beyond this list, ask for a full security review.

### Fix in this order

1. Don't collect it, or drop it at the first step
2. Don't send it: cut the fields or pages the model doesn't need, and check that a record is valid before sending it, so nothing goes out for work you then throw away
3. Don't log it: log IDs, sizes, timings and versions in place of content
4. Limit it: who can read it, encryption, and a date when it's deleted
5. Be able to delete one person's data everywhere, including files, traces and evals

Test the deletion on a made-up person, then search every place in the table for them.

Whether a law or contract allows something is a question for the client's compliance person. Write it down as a question for them, with the facts they need.

## Part 2: work out the cost

### Measure first

Take token counts from real runs, from the usage the API returns. Guesses based on page counts are often far off, because of long prompts, images, retries and reasoning tokens. If nothing has run, run ten typical documents and two of the longest, with the user's approval since it costs money.

If no real model is connected yet, the cost is unknown. Say so, give the formula and list what to measure. Token counts from a stand-in mean nothing.

Save one line per model call:

```json
{"doc": "inv-001", "model": "model-name", "input_tokens": 5200, "output_tokens": 640, "seconds": 4.1}
```

Look up today's prices on the provider's pricing page and write them in `prices.json`, per million tokens. Don't use remembered prices. The script refuses zeros and prices with no source.

```json
{"model-name": {"input": 0.0, "output": 0.0, "source": "link to the pricing page", "checked": "2026-12-29"}}
```

```bash
python3 <skill-folder>/scripts/llm_cost.py calls.jsonl prices.json --docs-per-month 1500
```

It prints the average, the most expensive document, calls per document and a monthly figure. With `seconds`, it also shows how long half and 95% of documents take. Agree a limit for the 95% figure, because an average hides the people who wait longest. Cached, batch and image prices can differ, so add them by hand if the project uses them. Add the other costs beside it: file reading or OCR, hosting, storage, and the time people spend on review, which is often the largest.

### Look for waste

- Work repeated on documents that haven't changed. Store the result of each step, such as extracted text and embeddings, so a second question or a new prompt doesn't pay for the first steps again.
- Retries with no limit, or a retry on an error that will never succeed
- The whole document sent when one page is needed
- A long fixed prompt sent each time without caching
- A large model on a step a smaller model or plain code does as well. Check with evals before switching. `ai-approach` compares setups, and works out whether sending easy cases to the smaller one pays off.
- Agents with no limit on steps

### Put limits in

A cap on retries, a maximum input and output size, a daily spending limit that stops the job, and an alert before it's reached. Say what users see when the limit hits.

## Report

```markdown
# [Feature]: where the data goes and what it costs

**Ready for real data?** [Yes, no, or yes once these are fixed]
**Cost:** [per document, and per month at a stated volume], measured from [n] runs. Or: unknown, because [reason], and here's what to measure.

## Where personal data goes
| Data | Place | Needed? | Kept for | Who can see it |

## Fix list
[Ordered, with file and line]

## Cost
[Table, assumptions, and what doubles it. Which limits and alerts exist, each with where it's set.]

## Questions for the client's compliance person

## Not checked
```

Say "unknown" where you don't know. A client's security team will check, and one wrong answer costs more trust than five honest gaps.
