# RAG design choices

## What to add, and when

Start with the first column. Move right only when the test questions show the problem.

| Part | Start with | Add this | When you see |
|---|---|---|---|
| Splitting | Headings, then paragraphs, with a size limit | Search small pieces, send the section around them | Answers miss the sentence just before or after |
| Labels | Title and nearest heading on each passage | A short description of each passage, written by a model | Passages that make no sense alone |
| Search | Meaning and keywords, merged | A reranker over the top 50 or so | The right passage is found but ranks too low |
| Question | As typed | Rewrite it using the conversation | Follow-ups such as "and for part-timers?" |
| Question | One search | Split it into two searches | Questions that compare two things |
| Storage | The database you already have, if it supports vectors | A separate vector database | Measured speed or size problems |
| Freshness | Rebuild on a schedule | Update when a document changes | Answers are out of date for too long |

### Sizes to start from

These are places to start measuring, and not targets:

| Setting | Start with | Change it when |
|---|---|---|
| Passage size | 200 to 500 words, never cutting a table or a numbered step | Answers miss what was just before or after: larger, or send the section around it. The right passage is found and buried in other topics: smaller. |
| Overlap | None if you split at headings. One or two sentences if you have to cut long text. | A sentence and its condition end up apart |
| Passages sent | 5 to 8 | Lists and two-part questions fail: more. Answers mix topics: fewer. |
| Candidates before a reranker | 30 to 50 | The needed passage isn't among them |

Change one at a time and run the questions again. Scans need their text read first. `document-extraction` has a part on that.

Each addition costs time and money on every question and is one more thing to break. Keep it only if it helps on the test half.

## Merging meaning and keywords

The two scores use different scales, so merge by rank. Reciprocal rank fusion is common: for each passage, add up 1 / (60 + its rank) from every list it's in. It favours passages that do fairly well in both. Taking turns between the lists protects a passage that's the best in only one. Try both on your questions.

## Limits to check before choosing

Look these up in current documentation: the longest text the embedding model reads (the rest is cut off without an error), its languages, whether the provider stores text and where, the price per question at your volume, and whether the vector store can filter by access while searching.

## Files for retrieval_eval.py

`questions.jsonl`, one line per question:

```json
{"id": "q1", "split": "dev", "kind": "plain", "question": "How long is a parcel held?", "needs": ["storage-policy#hold-time"]}
{"id": "q2", "split": "test", "kind": "not covered", "question": "Do you ship to the moon?", "needs": []}
{"id": "q3", "split": "test", "kind": "no access", "question": "What do drivers earn?", "needs": [], "forbidden": ["pay-bands#drivers"]}
```

- `needs` lists every passage the answer depends on. It's empty when the documents don't cover it.
- `forbidden` lists passages this person must not receive, because of access or because they were replaced.
- `as` lists the groups of the person asking, such as `["drivers"]`. It's needed with `--access`.

For `--access`, export the access list stored with each passage, one line each: `{"id": "pay-bands#drivers", "groups": ["finance", "hr"]}`. Take it from the index and not from memory, so the test checks what's really there. For something everyone may see, use a group that everyone is in.
- If two passages hold the same answer and either will do, put them together: `"needs": [["faq#hold", "storage-policy#hold-time"]]`.
- `split` and `kind` are optional.
- Renamed passages make old tests pass without testing anything. Save every passage ID in the index to a text file, one per line, and add `--index ids.txt` to catch names that no longer exist.

`results.jsonl`, one line per question, best first:

```json
{"id": "q1", "passages": ["faq#hold", "storage-policy#hold-time", "claims#late"]}
```

Use the same code path the app uses. A separate test script that searches slightly differently gives numbers that aren't true for users.
