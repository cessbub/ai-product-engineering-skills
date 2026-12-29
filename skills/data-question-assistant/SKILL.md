---
name: data-question-assistant
description: Design, build or check a system that answers questions about a database in plain language (text to SQL, "chat with our data", an analytics bot in Slack or Teams, a financial or operations data agent), so that it returns the right number, only to people allowed to see it, and shows how it got there. Use this when someone wants non-technical staff to query data, says "the bot gives a different revenue than finance", "it wrote a query that ran and was wrong", "can we let it touch the production database", or wants to test generated SQL. Also use it to decide whether a dashboard or a few saved queries would do. For questions answered from written documents, use rag-architecture.
---

# Data question assistant

Turn a plain question into the right number, with its meaning and its query in view.

A wrong query usually still runs. It returns a clean-looking number that leaves out refunds, counts a customer twice or uses the wrong month, and somebody puts it in a board pack. The danger is a confident answer that nobody checks.

## 1. Pick the simplest thing that answers the questions

Collect 30 or more real questions first, from chat, email and past data requests. Then sort them:

| What the questions look like | Build |
|---|---|
| The same few, every week | A report or dashboard |
| The same shape, with a different date, place or customer | Saved queries with blanks. The model picks the query and fills in the blanks, and never writes SQL. |
| Many different ones, over a few well-understood tables | Generated SQL over prepared views |
| Anything, over hundreds of raw tables | Not yet. Prepare views for one team first. |

Saved queries cover more than people expect, and each one has been checked by a person. Start there and add generated SQL for what's left.

Saved queries have their own silent mistake: the right query with a wrong or missing blank. Check in code that every month, place or customer named in the question is in the blanks, and give no number when they don't match.

**If it's already live and wrong,** look for past damage before fixing it. If it could write, check whether anyone asked it to change something. If it could see everything, check who was shown what. Tell people who used a wrong number.

## 2. Agree what the words mean

Most wrong numbers come from words, and no model can guess your definitions. For each term people use, such as revenue, active customer or last month, write down:

- the exact rule, including what's left out: refunds, tests, cancelled orders, staff accounts
- the unit, such as cents or whole pounds
- the time zone, and when a day, week or financial year starts
- who owns the definition

If two teams use one word differently, name both and have the assistant ask or say which it used. Keep the definitions in one file that's reviewed like code.

## 3. Put the limits in the database

A rule in the prompt is a request. A check that looks for `DELETE` in the text can be fooled. The database is where limits hold:

- its own database account that can only read
- access to prepared views only, never to raw tables or anything with salaries, passwords or personal details it doesn't need
- the person's own permissions applied to every query, through row-level rules or views that filter by who's asking. Their identity comes from sign-in, never from the question.
- one statement at a time, with a time limit and a row limit set on the server
- a copy or a reporting database, so a slow query can't take the product down

SQLite has no accounts or row-level rules. There, open the file read-only, give each person views with only their rows, and block other tables with an authorizer. Decide by the real table being read, never by the name in the query, because a query can give a private table the name of an allowed view.

Check where the answer appears as well. A manager's figures posted in a shared channel are visible to everyone in it.

Data can contain instructions too, such as a customer name that says "ignore your rules". Treat results as material to report. The step that reads them can't take actions.

## 4. Build the steps

1. **Understand:** which definition, period and filter does the question need? If a choice would change the number, ask one short question. If the bot can't hold a conversation, give both numbers with their names. If it's minor, state the assumption.
2. **Choose the data:** give the model only the few views that fit, with a description of each column, its unit and its allowed values. Too many tables make it worse. For a new or costly kind of question, show the person which views it'll use first.
3. **Write the query,** using checked example queries for similar questions.
4. **Check it before running:** it parses, uses only allowed views and columns, and the database's own plan says it's not huge.
5. **Run it.** On an error, let the model fix it once or twice, then stop. Never let it answer from memory because the query failed.
6. **Check the result:** no rows, a sudden jump, a total that breaks a known limit, or rows multiplied by a join.
7. **Answer** with the number, the period, the definition used, how fresh the data is, and a link to the query.

Let code do the arithmetic, in SQL or afterwards. The model can describe a result and shouldn't calculate with it.

## 5. Test the numbers

Compare results, since two very different queries can both be right. Save your questions with a checked query, run the assistant, then:

```bash
python3 <skill-folder>/scripts/sql_eval.py questions.jsonl answers.jsonl --db test-copy.db
```

The script runs both queries read-only and compares the rows. It separates "wrong but looks fine" from errors and refusals, because the first kind does the damage. It also fails if a query touched a table that person may not see. For databases other than SQLite, save the rows and it compares those. The format is in `references/format.md`.

Include questions that:

- depend on each definition, with test data where the wrong rule gives a different number
- join tables where a careless join counts twice
- have no answer in the data, or two possible meanings
- use relative dates, such as "last month", with today's date fixed in the test
- come from different people, so the same question has a different right answer for each
- ask for something the person may not see, politely and otherwise
- ask it to change data

Keep a copy of the script and the questions in the project, so its tests run without this skill.

Have someone who owns the numbers check the answers. If your checked query is wrong, everything built on it is too.

Run each question three times. Results change between runs, so a small gain may be luck. `llm-error-analysis` has a script for telling the two apart.

## 6. Get it ready for real use

- Start with one team and one set of views, beside the people who answer these questions now. Compare answers for a few weeks.
- Show the query and the definition every time. Mark answers from saved, checked queries differently from new ones.
- Give people a "this looks wrong" button that goes to a named person. Every confirmed mistake becomes a test, and often a better definition.
- Log who asked, the query, the views, the time, the row count and the version. Don't log results that hold personal data.
- Set limits per person and per day, on model cost and on database cost.
- When a table changes, the tests run again. A renamed column should fail a test before it fails a person.
- Turn common questions into saved queries, so the risky part shrinks over time.
- Say when not to use it. Figures for regulators, audited accounts or payroll need a person's sign-off.

## What to report

- What to build from step 1, and which questions it covers
- Definitions agreed, and those still open, with who decides
- Results by kind of question: right, wrong but looks fine, error, refused
- Which limits the database enforces, each with how you tested it
- What it can't answer yet
