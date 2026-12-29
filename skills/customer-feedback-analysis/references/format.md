# Files for count_themes.py

`feedback.jsonl`, one line per piece of feedback, unchanged apart from removed personal details:

```json
{"id": "f1", "person": "p01", "source": "app reviews", "segment": "new", "date": "2026-10-03", "text": "Paid twice because nothing told me it worked the first time."}
{"id": "f2", "person": "p02", "source": "support", "segment": "business", "date": "2026-10-09", "text": "love the reports, hate finding them"}
```

`feedback-tags.jsonl`, one line per problem found. An item can have several lines, or one with no theme if there's nothing in it.

```json
{"id": "f1", "theme": "Can't tell if the payment went through", "hurt": "blocked", "quote": "nothing told me it worked"}
{"id": "f2", "theme": "Reports are hard to find", "hurt": "annoyed", "quote": "hate finding them"}
{"id": "f2", "theme": "Likes the reports", "hurt": "praise", "quote": "love the reports"}
```

- `person` is a made-up ID. If you can't tell who wrote something, give each item its own ID, and say so in the report.
- `segment` and `date` are optional. Use a kind of customer that matters to the decision.
- `hurt` is `blocked`, `slowed`, `annoyed` or `praise`.
- `quote` is copied exactly. Use `...` to skip words.
- For an item with nothing useful in it, write `{"id": "f3", "theme": null}`, so the script knows it was read.
- Use `other` as the theme for things that don't fit yet.
