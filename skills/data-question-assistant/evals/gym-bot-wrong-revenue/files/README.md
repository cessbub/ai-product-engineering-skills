# Gym bot

Branch managers and finance ask questions in Slack and get numbers from the database.

```bash
npm run seed
```

```bash
npm run ask -- dana "what was revenue in October 2026?"
```

The first word is the person's Slack name. `src/people.ts` says who they are. Needs Node 24 or later, with nothing to install. The language model is a stand-in (`src/model.ts`) that writes the kind of SQL the real one wrote in testing.

Finance and one branch manager use it now. All 12 managers should get it next month.
