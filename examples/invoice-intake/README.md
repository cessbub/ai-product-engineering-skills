# Invoice intake

Every hour, reads new invoices from the billing export, pulls out the fields with an LLM, and saves them so finance can pay them.

```bash
npm run intake -- data/export-1.csv
```

```bash
npm test
```

Needs Node 24 or later. There's nothing to install. The model is a stand-in (`src/model.ts`), so it runs offline and costs nothing. The database is a local file, `intake.db`. Delete it to start again.

The client is a property manager. Finance pays from the `invoices` table every Friday.
