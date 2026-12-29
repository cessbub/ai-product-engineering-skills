---
name: support-case
description: Use this to work on one customer's problem or support ticket. Covers finding the cause in the logs, writing the reply, and when to escalate.
---

# Support case

Get one customer working again, tell them the truth on the way, and write it down so the next person doesn't start again.

## When to use this

Use this for "a customer says it isn't working", "their device is offline", "look into this ticket", "investigate this complaint", "write a reply to this customer", "should we escalate this", "are we about to miss our SLA", or "write up this bug for the devs". For patterns across many tickets use customer-feedback-analysis, and if many customers are affected right now use incident-response.

## 1. Read the case

Write down what the customer said, in their words, apart from what you think it means. "It's broken again" holds two facts: it isn't working, and it has happened before.

Then collect:

- Who, which account, which plan, which device or version
- What they tried to do, what happened, and the exact message
- When it started, with the time zone, and whether it still happens
- What it stops them from doing
- What they've already tried, and earlier tickets about it

Before you share account details or change anything, confirm that this person owns the account, in the way the company has agreed. Knowing a name and an email isn't proof, and "urgent" is how people get talked into skipping it. If they can't be confirmed, help with general steps only, and tell the user.

Ask for what's missing in one message, with at most three questions. Never ask for a password, a full card number or a code sent to their phone.

## 2. Decide how urgent it is

| Level | When | Do |
|---|---|---|
| Now | Safety, money taken wrongly, someone else's data shown, or many customers at once | Tell the person on call, then `incident-response` |
| Today | They can't do the main thing, with no way around it | Work on it now |
| Soon | There's a way around it | Give them the way around first |
| Later | A question or a wish | Answer it, or pass it on |

Check what they were promised, such as a reply within four hours, and when that runs out. If it'll be missed, tell the person in charge before it happens and tell the customer when they'll hear more. Look for other tickets from the last day with the same symptom, because three of them make an incident.

## 3. Look at what happened

Go to the logs with a customer or device ID and a time range. Look a little before the first failure.

Make a short timeline: the time, what happened, and where you saw it. Convert everything to one time zone. The last thing that worked is as useful as the first thing that didn't.

For a device that's offline, go along the path and find the last point that works: power, the device itself, their network, the internet, your service, their account.

Look only at this customer's records, and only at what you need.

## 4. Find the cause

List what could explain all the facts, then find the check that rules out the most. Ask what's different: this customer against one who's fine, today against yesterday.

Mark each conclusion:

- Confirmed: you saw it happen, or made it happen in a test account
- Likely: it fits everything, and one check is missing
- Unknown: say so, and say who could find out

Don't tell a customer it's their network because nothing showed up in yours.

## 5. Fix it, or pass it on

Give the safest step first, one at a time, and say what they should see after each. Warn them before anything that wipes settings or data.

Refunds, account changes and anything done to their data need a yes from whoever's allowed to decide.

Pass it to engineering when you've confirmed a bug or run out of safe steps. Send this:

```markdown
**What's wrong:** [one sentence]
**Who's affected:** [this customer, or how many]
**Steps to see it:** [numbered, or "couldn't repeat it, tried X"]
**Expected and actual:** [both]
**When, versions, IDs:** [exact, with time zone]
**What the logs show:** [the few lines that matter, personal details removed]
**Ruled out:** [what, and how]
**Way around it:** [or none]
```

## 6. Write to the customer

1. Say what happened, in plain words, and that you're sorry if it's your fault.
2. Give them the step to take, or what you're doing.
3. Say when they'll hear from you, and keep to it even without news.

Match their language and how formal they are. Don't promise a date someone else has to meet, blame a colleague, or say "resolved" before they've confirmed it. Leave out internal names, other customers and guesses.

Show the user the reply. Don't send it, change the ticket or refund anything without a yes.

## 7. Close it

It's solved when the customer says it works, or you've seen it work. Write the cause and the fix in the ticket. If this was the third time, write a help article or raise the bug again with the count.

## What to tell the user

The cause and how sure you are, the reply ready to send, and what needs a decision. Say if a promised time is close.
