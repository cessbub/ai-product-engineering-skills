# Drawing a system with the C4 model

C4 is four levels of zoom. Each picture answers one question for one kind of reader, so you don't end up with everything in one drawing.

| Level | Shows | For |
|---|---|---|
| 1. Context | Your system as one box, the people who use it and the other systems it talks to | Anyone, clients included |
| 2. Containers | The parts that run separately: web app, API, database, worker, file storage. It has nothing to do with Docker. | Engineers, and whoever runs it |
| 3. Components | The main pieces inside one of those | People changing that part |
| 4. Code | Classes and functions | Nearly nobody. Let a tool make it if you need it. |

Draw the first two. Add the third only for a part that confuses people, and skip the fourth.

## Rules that make them readable

- Every box has a name, what kind of thing it is, and what it's for in a few words.
- Every arrow says what happens: "sends the invoice to", not "uses". Say how, when it matters: "over HTTPS", "once a night".
- One level for each picture. A database table doesn't belong beside a customer.
- Mark what's yours and what isn't, and where personal data goes.
- Put the title, the level and the date on it.
- Keep it as text in the repo, so it changes in the same pull request as the code.

## Example

A context picture for a made-up invoice reader:

```mermaid
flowchart LR
  clerk["Accounts clerk<br/>(person)"] -->|"checks doubtful invoices in"| app["Invoice reader<br/>(our system)"]
  supplier["Supplier<br/>(person)"] -->|"emails invoices to"| mail["Mailbox<br/>(outside)"]
  app -->|"collects new invoices from, every 5 minutes"| mail
  app -->|"sends page text to"| model["Model provider<br/>(outside, personal data)"]
  app -->|"saves approved invoices in"| books["Accounting system<br/>(outside)"]
```

And what's inside it, one level down:

```mermaid
flowchart LR
  web["Review page<br/>(web app)"] -->|"reads and corrects"| db[("Database<br/>invoices, corrections")]
  worker["Reader<br/>(background job)"] -->|"saves values and quotes"| db
  worker -->|"keeps originals"| files[("File storage")]
```

If you can't label an arrow, you've found something nobody has decided yet.
