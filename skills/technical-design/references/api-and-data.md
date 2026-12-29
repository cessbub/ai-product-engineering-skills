# Designing the data and the API

These two are the hardest to change once other people depend on them. Settle them on paper.

## The data

1. List the things the business talks about: an order, a customer, an invoice. Use their words as names.
2. For each, ask what makes it unique in real life. An invoice is one supplier plus one invoice number. Put that in the database as a rule, because code forgets.
3. Draw how they connect: one customer has many orders, an order can have many products.
4. Write each fact once. A customer's address in three tables will disagree with itself.
5. Then break rule 4 on purpose where history matters. The price on an order is the price that day, so copy it.

| Decide | Usual answer |
|---|---|
| Money | A whole number in the smallest unit, plus the currency |
| Times | Stored in UTC with a zone. For "every day at 9", store the place's time zone too. |
| Something unknown | Empty, and different from zero or "none" |
| Status | A fixed list, and which can follow which |
| Deleting | Really gone, or marked as gone? Personal data may have to really go. |
| History | Who changed what and when, for anything people argue about |
| More than one client | A client ID on every row, and a rule in the database that checks it |

Then write the five questions the app will ask most, such as "open orders for this customer, newest first". Each needs an index that fits. Don't add indexes for questions nobody asks, since each one slows down saving.

For reports and analysis, use a separate copy: one row for each event, with the details people group by next to it. Say in one sentence what a row is.

**Changing it later.** Never rename or remove in one step while people are using it. Add the new column, write to both, copy the old values across, read from the new one, and remove the old one in a later release. Each step works with the version before it.

**For AI features,** keep the original input, the answer, the model and prompt version, and what a person changed. You'll need all four to find out why something was wrong.

## The API

Write one real request and one real reply for each action before any code. Most problems show up there.

| Decide | Usual answer |
|---|---|
| Names | Things and not actions: `POST /orders`, `GET /orders/42` |
| Reply after creating | The created thing, with its ID |
| Lists | Always in pages, with a limit the server sets |
| Errors | One shape everywhere: a code for programs, a sentence for people, and which field |
| Who's asking | Checked on every request, along with whether this record is theirs |
| The same request twice | A key sent by the caller, so a retry doesn't make a second order |
| Slow work, such as a model call | Reply at once with an ID, and let them ask for the result |
| Too many requests | A limit, and a reply that says when to try again |

- 200 with an error inside confuses every tool. Use 400 for a bad request, 401 for not signed in, 403 for not allowed, 404 for not found, 409 for a conflict, 429 for too many, and 500 for our fault.
- Don't send back what the caller doesn't need. Whole records leak things.
- Adding an optional field is usually safe. A new required one breaks everyone who calls it. Removing one, renaming one or changing what it means breaks people. When you must, offer the new version beside the old one, and give a date.

A contract you can test beats a description. Keep the examples as tests, on both sides.
