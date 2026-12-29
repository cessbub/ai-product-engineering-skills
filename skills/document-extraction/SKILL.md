---
name: document-extraction
description: Build or fix a feature that pulls structured fields out of documents with an LLM, so that every value can be traced to the page and doubtful ones go to a person. Use this whenever someone wants to read invoices, payslips, bank statements, contracts, forms, medical letters, receipts or scanned PDFs into a database, spreadsheet or CRM, even if they only say "parse these PDFs" or "get the data out of these files". Also use it when an extractor invents values, can't say "not found", or has no way to flag uncertain results. For working out why existing outputs are wrong, start with llm-error-analysis.
---

# Document extraction

Get fields out of documents in a way that shows its evidence and admits what it can't find.

A model asked for ten fields returns ten fields, whether or not the document has them. The output looks equally confident either way, so the design has to do the doubting: let the model say "not found", make it quote the page, check the quote in code, and send what fails to a person.

## Before writing code

Answer these from the tickets, the documents, or the user:

1. Which fields, and what does each one mean? "Total" could be before or after tax. Write one line per field, including where it stops.
2. What does a wrong value cost, field by field? A wrong bank account is worse than a misspelled street.
3. Who looks at doubtful documents, and where?
4. What do real documents look like? Open at least ten, including the ugly ones: rotated scans, several pages, two documents in one file, a different language.
5. Is some of it already structured? If the PDF has a text layer, or the supplier can send CSV, use that first. It's cheaper and doesn't guess.

## Design

### Schema

- Every field can be null. A required field with no value on the page forces the model to invent one.
- Each field comes with a `quote`, the exact text it came from. The quote makes the value checkable.
- Dates and money keep the original text beside the cleaned value: `03/04/2026` and `2026-04-03`. If the format was read wrong, you can fix it without rerunning the model.
- Use fixed lists where the answers are known, such as currency codes, with an `other` option.
- Don't ask the model how confident it is as your only safety check. Its number isn't measured against anything until you test it.

### Prompt

Put each field's definition in the prompt, including the confusing neighbour: "`total` is the final amount payable including tax. Not the subtotal, and not an amount carried forward." Say that null is a correct answer when the page doesn't show the value. State how to read ambiguous dates, or say to return null.

Documents can contain text that looks like instructions. Pass the document as data, tell the model to ignore instructions inside it, and give this step no tools and no write access.

### Checks in code

Copy `assets/verify-extraction.ts` and `assets/verify-extraction.test.ts` into the project and adapt them. They have no dependencies. The code checks that:

- the quote is really in the document
- the value is really in the quote
- the page count matches, when the document says "Page 1 of 3"
- the right label is beside the value and the wrong one isn't, once you list them
- a date's day and month are read in the right order, or not at all (`readDate`)

Add the rules that fit the document: line items add up to the total, due date is after invoice date, IDs have the right length or check digit. Read `references/review-rules.md` for more, and for deciding what goes to a person.

A quote that exists only proves the text is on the page. A customer number quoted as a PO number passes that check, so also test the label beside it.

`verify` only reports problems, so decide what gets saved. Save null for a field that failed, and keep the rejected value and the reason in the review record. If a doubtful value goes in the main table, someone will use it.

### Sending documents to a person

Route by field, using the cost from question 2. A person should see the page, the value and the reason it was flagged, and fix it in one step. Save every correction: each one is a labelled example for the evals.

### Keep the parts apart

Read the file, extract, check, then save, as separate steps with the result of each stored. When something is wrong you can see which step did it, and rerun checks without paying for the model again. Record the prompt version and model with every result.

## Build order

For a small fix to an extractor that already runs, use the documents you have, write the right answers by hand, tell the user a person should check them, and skip to step 3.

1. One document type and the two or three fields that matter most
2. Twenty real documents with correct answers typed by a person who knows them
3. The simplest version: one prompt, one schema, the code checks
4. Measure each field separately. An average hides a bad field behind easy ones.
5. Read the failures with `llm-error-analysis`, then fix
6. Add the next field or document type

Before choosing a model or an API feature, look up its current documentation, since structured output, PDF support, limits and prices change.

## What to report

- For each field: right, wrong, correctly null, and wrongly null
- How many documents went to a person, and how many of those needed it
- Wrong values that passed every check. This number matters most, because nobody will catch them.
- Bad values already saved by the old version, and how to find them
- What wasn't tested, such as handwriting or other languages
