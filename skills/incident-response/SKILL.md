---
name: incident-response
description: Use this when something live is broken or harming people right now, such as an outage, wrong answers, double charges, a leak or a huge bill. Also for root cause analysis and postmortems.
---

# Incident response

Stop the harm first, understand it second, fix it properly third.

Under pressure people change three things at once, and then nobody knows what helped or what broke. Go one step at a time, write down each thing with its time, and keep the evidence.

## When to use this

Use this for "production is down", "users are getting wrong answers", "the AI suddenly got worse", "we leaked someone's data", "the bill exploded", "write the incident report", "root cause analysis", "RCA" or "write a postmortem". For bugs nobody is hurt by yet, use debugging. For checking before launch use product-engineering-workflow.

## Ground rules

- Looking is free. Changing anything live needs a yes from the person in charge: restarting, going back a version, switching off, editing data, clearing a queue. Say what it'll do, what could get worse and how to undo it.
- One change at a time. Watch what happens before the next.
- Save evidence before it's gone: logs, the failing input and output, the versions running, a copy of affected rows. A restart can erase it.
- Say "I don't know yet". A confident wrong cause costs more than an open question.
- Don't put personal data or keys in the notes.

## 1. Find out how bad it is

In the first few minutes, answer from evidence:

- What do people see? Try it yourself if that's safe.
- Who's affected: everyone, one group, one person?
- When did it start? Find the last time it definitely worked.
- Is it still happening, and is it getting worse?
- Is anyone being harmed: money, health, privacy, wrong decisions?

If personal data was exposed, or someone may be hurt, tell the user at once who needs to know: the person responsible for privacy or safety, today. There may be a legal deadline for telling people. That's their call to check, so don't guess it.

## 2. Stop the harm

Choose the quickest thing that can be undone, even if you don't know the cause:

| Option | Good when | Watch out for |
|---|---|---|
| Cut off access | A key, a link or data got out, or someone's in who shouldn't be | Switching a feature off doesn't stop a stolen key |
| Switch the feature off | It's giving wrong answers or showing too much | People need another way to do the job |
| Go back to the last version | It started after a release | Database changes may not go back |
| Fall back to people or plain rules | The model or provider is the problem | Someone has to have the time |
| Pause the job, keep the queue | It's saving bad or double data | The backlog afterwards |
| Limit or cap it | It's cost or load | It hides the cause |

If something leaked, go through these with the user, who has to do them or say yes:

1. Replace every key that could have been seen. Make the new one, switch over, then turn the old one off. Deleting it from the code isn't enough.
2. Close public links, shared folders and storage. End sessions, and take back access that was given.
3. Keep the access logs before they expire. They show who saw what, and since when.
4. Look for what else that key or account could reach.

`security-check` finds how it happened. Then come back here to tell people.

Wrong and running is usually worse than off. Recommend one, say why, and wait for the yes.

Check that it worked, from the outside, the way a user would.

## 3. Find the cause

Write the timeline first: what changed, and what happened, each with a time and where you saw it. Put all times in one time zone. Something that changed just before the start is a suspect, and it isn't guilty yet.

For AI features, check these early:

| What changed | How to tell |
|---|---|
| The model, or its version | The version saved with each call. Did it change with no release? |
| The prompt, settings or tools | The release history, including anything edited in a dashboard |
| The documents or index | When it was last built, and how many passages it has |
| The inputs | Compare ten recent ones with ten from last week. New customer, new layout, new language? |
| The provider | Its status page, error rates, slower replies |
| The amount | Retries, a loop, one user sending thousands |
| Nothing | It was always wrong, and someone noticed today. Check older outputs. |

Then test one explanation at a time. Say what you'd see if it were true and what you'd see if it weren't, and go and look. Running the same input through the old and new version often settles it in minutes. An explanation has to fit everything, including why it started when it did and why some people aren't affected.

## 4. Fix it

Make the smallest fix that deals with the cause, with a test that fails without it. Try it on a copy, release it the normal way, and switch things back on for a few people first. If the quick fix isn't the real one, write down what's still owed.

## 5. Repair what it touched

Turning it off doesn't undo what it did. Find every record, message, payment or decision made between the start and the stop, and work out which are wrong. Show the user the list and the plan. Change nothing until they say yes, keep a copy, and check a few by hand afterwards.

## 6. Tell people

Draft messages for the user to send. Never send them yourself. `client-communication` helps with wording bad news.

- Early, to people affected: what's happening, what to do meanwhile, when they'll hear more. No guesses about the cause.
- When it's over: what happened, what it meant for them, what was put right, and what they need to do.
- Plain words. Don't say "some users may have experienced". Say who and what.

## 7. Learn from it

Within a few days, write `incident.md` from `assets/incident.template.md`. Ask how the system let it happen, and leave out whose fault it was. "Someone made a mistake" isn't a cause, because someone will again.

`references/root-cause.md` goes through a root cause analysis step by step. Look for what set it off, why that could do harm, and why nobody noticed. Most incidents have all three.

- What would have caught it before release? Add that eval or test.
- What would have told us sooner? Add that alert.
- What made it slow to fix? A missing switch, a missing runbook, one person who knew?

Choose two or three actions with a name and a date. Twenty actions means none. If the project has a production checklist, find the line that would have stopped this.

## What to tell the user

During it, keep to four lines: what people see now, what you know, what you suggest and what you need a yes for. Repeat when something changes.

Afterwards: what happened in two sentences, what was put right, what's still wrong, and the two or three actions.
