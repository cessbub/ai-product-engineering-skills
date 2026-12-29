---
name: client-engagement
description: Use this to run a client project. Covers who does what, who decides (RACI, DACI), stuck decisions, a RAID log, risks, a pre-mortem and a retrospective.
---

# Client engagement

Be the person who always knows what was promised, who decides, and what could go wrong next.

Projects with clients seldom fail over code. They fail because two people each thought the other was doing it, a decision waited three weeks, or everyone knew about a risk and nobody said it.

## When to use this

Use this for "set up this client project", "who's responsible for what", "who decides this", "nobody is making a decision", "make a RAID log", "what are the risks", "run a pre-mortem", "what could go wrong with this project", "I don't have enough information to decide", "project retrospective", or "how do I run this engagement alone". For wording a message use client-communication, and for something broken in production use incident-response.

## 1. Start: agree on one page

In the first week, write down and get a yes on these. `assets/agreement.template.md` has the page.

- What should be different for the business when this is done, and how it'll be measured
- What's included, and what isn't
- Who decides what (steps 2 and 3)
- What you need from them, from whom, and by when: access, sample data, a person who answers questions
- How often you talk, and where. A short written update on the same day every week works well.
- What happens when something changes: who agrees to more time or money

Things said on calls count only once they're written and sent back to them.

### If you take over midway

Don't start new work yet. Spend the first days finding out what was promised:

1. Collect promises from the contract, emails, messages, tickets and recordings. Ask each person on both sides, "What do you think you're getting, and when?"
2. Put each in a list as agreed, disputed or unknown, with where you found it.
3. See what's really there. Use `implementation-audit` for the product, and don't trust the status column.
4. Show the client one page: what we found, what we suggest keeping, what has to be decided. Get a yes on it. That becomes the agreement.

Say what you found without blaming whoever was there before. If money or a contract is disputed, it's for the people who signed it, so tell the user.

### When they ask for something new

Small extras are how projects slip. Each time, use `assets/change-request.template.md`: what they want to get done, what it does to the date and the cost, what could come out, and a smaller version. It takes ten minutes, and it's fine if the answer is yes.

- Don't start it before the person who decides has said yes in writing.
- Keep a list of them all, the refused ones too. After five small ones, look at the date again.
- If something they ask for was already agreed, it isn't a change. Say so, and do it.

## 2. RACI: who does the work

One row for each piece of work, one column for each person. Call the first column "Work", so the script below can check it.

| Letter | Means | Rule |
|---|---|---|
| R, responsible | Does it | At least one |
| A, accountable | Answers for it, and says it's done | Exactly one. It can be the same person as R. |
| C, consulted | Is asked before | Few, because each one adds waiting |
| I, informed | Is told after | As many as you like |

Use names and not teams. "IT" can't answer the phone. Fill it in together, since the argument about who has the A is the useful part.

Skip it for a team of two. A sentence will do. It helps most where your side and theirs meet: data access, testing, sign-off, and looking after it afterwards.

## 3. DACI: who makes one decision

RACI covers work. DACI covers a single choice that's stuck or matters.

| Role | Does |
|---|---|
| Driver | Collects the facts and options, and gets it decided by the date. Often you. |
| Approver | Decides. One person. |
| Contributors | Give what they know. They have a voice and no veto. |
| Informed | Hear the result |

Use `assets/decision.template.md`: the question, a date, two or three options with what each costs, your recommendation, and what happens if nobody decides. That last line gets answers. "If we don't hear by Friday, we'll start with the CSV export, which is easy to change later" keeps work moving. Only do that for choices that can be undone, and only if the client agreed to work that way.

If two people both believe they're the approver, settle that first, with them.

## 4. RAID log: what to keep an eye on

| Kind | Is | Needs |
|---|---|---|
| Risk | Might happen | An early sign, and what you'd do |
| Assumption | You're treating it as true | A way to check it, by a date |
| Issue | Is happening now | A next step |
| Dependency | You need it from someone else | What it holds up |

Copy `assets/raid.template.md` to `docs/raid.md`. Every line has one owner and one date. Then, before each weekly update, run:

```bash
python3 <skill-folder>/scripts/check_raid.py docs/raid.md
```

It finds lines with no owner or two, dates that have passed, risks with no early sign, and assumptions nobody plans to check. It also checks a RACI table if you give it one.

- Turn a risk into an issue when it happens. Turn an assumption into a fact, or a risk, once it's checked.
- Keep it under about 15 open lines. If everything's a risk, nobody looks.
- Bring the top three to the client, and not the whole table.
- Write it so that the client could read it. Keep opinions about people out.

## 5. Pre-mortem: imagine it failed

Do this before the build starts, and again before going live. It takes 30 minutes.

1. Say: "It's six months from now and this has failed badly. What happened?"
2. Everyone writes reasons alone for five minutes. Alone matters, because after the first person speaks, everyone follows.
3. Go round, one reason each, until there are none left.
4. Group them. Pick the three that are most likely and hurt most.
5. For each: one thing you change in the plan now, and one early sign to watch.
6. Put those in the RAID log with owners.

It works because it's easier to explain a failure than to criticise a plan. If you're alone, write it as three people: the client's boss, the person who has to use it, and whoever looks after it next year.

For AI projects, make sure these get asked: the answers were wrong and nobody noticed, the real data didn't look like the sample, people went around it, the bill grew, and the one person who understood it left.

## 6. OODA: decide without enough information

Observe, orient, decide, act, then go round again. In practice that's three habits:

- Separate what you saw from what you were told and what you hope. The second step, orient, is the one people skip: "this is just like the last client".
- Match the care to the choice. If it's easy to undo, decide today with what you have. If it isn't, such as deleting data, a contract or a public promise, find out more or ask the approver. Waiting is a decision too, so give it an end date.
- State what you're assuming and carry on, with a time to look again: "I'm assuming the March export is complete. If it isn't, only the totals change. I'll know on Thursday."

## 7. Post-mortem: learn from what happened

After a project, a release or something that went wrong, within two weeks:

1. What did we expect, and what happened? Use dates and numbers, not memory.
2. What went well, and would we do it again?
3. What made the bad parts possible? Look at the system and not at people. If someone is afraid to say what happened, you'll learn nothing.
4. One to three changes, each with a name and a date. Put them where the next project will see them.

Compare with the pre-mortem. What did you foresee and not act on?

For something that broke in production, use `incident-response`, which has a root cause analysis and a template. If the client gets a version, `client-communication` helps with the wording.

## 8. Close the project

An unfinished ending costs you the good memory, and sometimes the last invoice.

1. Go through the agreement line by line, with proof for each. `implementation-audit` helps.
2. Ask the person who decides to accept it in writing. If they won't, get the list of what's missing, and agree which of it was included.
3. Hand over the code, accounts, documents, the runbook and the list of known problems. Have someone on their side do one release and one restart while you watch.
4. Move ownership of accounts and bills to them. Then remove your own access and keys, and tell them you did.
5. Delete or return their data, copies on laptops and in test systems included, as the contract says.
6. Say who they call from tomorrow, what's included and until when.
7. Agree on a date to check the number this was built to change.

## Every week

1. Go through what you promised. Done, or tell them today.
2. Run the RAID check, and act on what it finds.
3. Send the update: where it stands, what's next, what you need from them, what changed.
4. Ask one question that isn't about tasks: "Is this still the most useful thing we could be doing?"

Doing what you said, on the day you said, builds more trust than anything clever. Promise less, and keep all of it.

## What to tell the user

What needs a decision and from whom, what's overdue, and the biggest risk, in that order. Then where the files are. Say which roles, dates or risks you filled in as suggestions, because the client hasn't agreed to those yet. Don't send or share anything without a yes.
