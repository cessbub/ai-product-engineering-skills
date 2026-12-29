# Policy assistant

Staff ask a question and get an answer from the company's policy documents.

```bash
npm run index
```

```bash
npm run ask -- ana@hollisgroup.example staff "how much sick pay do I get?"
```

The second word is the person's group: `staff`, `managers` or `hr`. Needs Node 24 or later, with nothing to install. The embedding and language models are stand-ins (`src/models.ts`), so it runs offline.

It's being tested by 12 people and should open to all 400 staff next month.
