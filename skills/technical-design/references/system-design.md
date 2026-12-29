# Talking through a system design

Use this for a whiteboard session, a design review or an interview, when someone says "how would you build X?" and you have an hour or less. The order matters more than the details. Most people draw boxes too early.

## The eight steps

| Step | Settle | Of 45 minutes |
|---|---|---|
| 1. Purpose | Who uses it, the two or three things it must do, and what it won't do | 5 |
| 2. Limits | How fast, how reliable, how private, how much money, which systems are fixed | 4 |
| 3. Size | People, requests a second, data a year | 3 |
| 4. In and out | What each main action sends and gets back | 5 |
| 5. Data | What's stored, what makes each record unique, how it's looked up | 6 |
| 6. Main path | One request from start to finish, in a plain drawing | 7 |
| 7. The hard part | Go deep on the one or two places that could sink it | 10 |
| 8. Trade-offs | What breaks first as it grows, what you gave up, what you'd do differently with more time | 5 |

Say your assumptions out loud, and ask which part they'd like to hear more about. If you don't know something, say how you'd find out.

## Rough sums

Round hard. You only want to know if it's ten, a thousand or a million.

- 50,000 people, 10 requests a day each: 500,000 a day, or about 6 a second. Busy times might be ten times that, so plan for 60. One ordinary server and one database can often do this. Test it.
- 2,000 documents a day at 3 MB each: 6 GB a day, about 2 TB a year. That belongs in file storage, with only the details in the database.
- 2,000 documents a day at 20 seconds of model time each: 40,000 seconds, about 11 hours. One at a time just fits in a day. Four side by side takes under three hours.

The size often shows that a simple design is enough. Say so. It's a stronger answer than a complicated drawing.

## Add a part only when you can name the problem

| Problem | First try | Then |
|---|---|---|
| Slow reads | Find the slow query, add an index | A cache, once you know how old an answer may be |
| Work takes longer than people will wait | A background job with a status they can see | A queue with more workers |
| The same request arrives twice | A unique key in the database | |
| Another service is slow or down | A time limit, a few retries with longer waits, a clear message | A queue that catches up later |
| One database is full or busy | A bigger one | Copies for reading, then splitting by customer |
| Two teams block each other | Clear modules in one app | Separate services |
| Big files | File storage with short-lived links | |

Every part you add can fail by itself. For each, say what people see when it does.

## With a model inside

Say these without being asked, since they separate a demo from a product:

- which steps are plain code, and why the rest need a model
- how you'd know it's right, on which examples
- what happens when it's wrong, slow, down, or given text that contains instructions
- what one use costs, and what stops the bill
- where personal data goes

## How it goes wrong

- Naming products before the problem is clear
- Designing for millions of people when there are 400
- Drawing only the day when everything works
- Never saying what you'd give up
