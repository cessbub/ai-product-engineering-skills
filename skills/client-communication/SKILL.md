---
name: client-communication
description: Write or rehearse what you say to a client, executive or their engineers, by choosing the structure that fits, from BLUF, the Pyramid Principle, SCQA, MECE and STAR, and by handling hard messages such as bad news, a missed date or a no. Use this for "write a status update", "email the client", "explain this to their CEO", "how do I tell them we're late", "how do I say no to this request", "make this clearer for executives", "structure this recommendation", "prepare me for a client meeting", or "help me answer behavioral interview questions". For turning a call into tickets and a recap use client-call-to-tickets, and for roles, risks and decisions across a project use client-engagement.
---

# Client communication

Say what they need to know, in the order they need it, so they can act without asking you again.

Clients can't see your code. They judge the work by what you tell them, and by whether what you said would happen did.

## 1. Work out who's reading

| Reader | Wants to know | Give them |
|---|---|---|
| Executive | Is it on track, what will it do for us, what do you need from me? | The answer, three reasons at most, one decision |
| Project owner | What's done, what's next, what's stuck, what changed? | A short update with dates and names |
| Their engineers | How does it work, what does it touch, how does it fail? | The design, the limits, the real error |
| The people who'll use it | What changes for me, and when? | One example from their day |

Then finish this sentence before you write: "After reading this, they will ___." If you can't, don't send anything yet.

## 2. Pick the structure

| You want to | Use |
|---|---|
| Give an update, or ask for something | BLUF |
| Recommend something to a busy person | Pyramid Principle |
| Explain a problem to someone who's new to it | SCQA |
| Break a big messy question into parts | MECE |
| Tell a story about your own work | STAR |

They fit together. SCQA can open a message, the pyramid can hold the middle, and MECE checks that the reasons don't overlap.

### BLUF: bottom line up front

The first line holds the conclusion and what you need. Everything else is there for people who want more.

> The import will be ready on Thursday 12 March, two days late. Nothing else moves. I need Marta's yes on the date format by tomorrow at noon.
>
> Why: two of your suppliers write dates differently, and we found it in testing.

Test it: if they read only the first line, do they know what happened and what to do?

### Pyramid Principle

Put the answer on top. Under it go the few reasons that hold it up, and under each reason the proof. Each level answers the question that the level above raises.

```text
Start with supplier invoices, and leave contracts for later.
  1. They cost the most time: 60 hours a month, from your own log
  2. We can check the answers: every invoice has a total to compare with
  3. A mistake is caught before anyone is paid
```

Speak in the same order. If you get cut off after one sentence, they've still heard the answer. People who doubt you may need the reasons first, so with bad or surprising news, give one line of context before the answer.

### SCQA

| Part | Says | Example |
|---|---|---|
| Situation | Something they already agree with | "Your team answers 300 questions a week from the policy handbook." |
| Complication | What changed, or what's wrong | "A third are answered from the old version." |
| Question | What that makes them ask | "How do we make sure people get the current one?" |
| Answer | Your recommendation | "Take the old versions out of search first. Then add an assistant that quotes the current one." |

Keep the first three to a few lines. If they'd argue with your situation, you've started in the wrong place. For someone in a hurry, put the answer first.

### MECE

Parts that don't overlap and leave nothing out. Use it when a question is too big to answer at once.

"Why are invoices late?" splits into: they arrive late, we enter them late, they wait for approval, or the bank pays late. Every late invoice belongs to one of those, and only one.

- Overlap test: could one case go in two boxes?
- Gap test: is there a case with no box? An "other" box is fine if it's small. If it's the biggest, split again.
- Good ways to split: by step, by who, by time, or by a sum such as price times amount.

It's a thinking tool. Don't show a client a tree with 30 branches. Show the branch that matters.

### STAR

Situation, task, action, result. It keeps a story about your work short and clear. `references/star.md` has the method, an example and the follow-up questions to expect.

## 3. Say it twice, for two readers

The same fact needs different words:

| For their engineers | For their executive |
|---|---|
| "The job isn't idempotent, so a retry after a timeout inserts the row again. We're adding a unique key on supplier and invoice number." | "If the connection drops, an invoice can be saved twice, and so paid twice. We're closing that gap this week, before any real payment runs." |

Neither is a simpler version of the truth. If the executive version hides a risk that the engineers' version admits, it's wrong.

## 4. Hard messages

| You have to | Do | Avoid |
|---|---|---|
| Give bad news | Today, by the channel they answer fastest. What happened, what it means for them, what you're doing, when they'll hear next. | Waiting until you have the fix |
| Miss a date | Say so as soon as you think it's likely. Give the new date, how sure you are and what caused it. Offer a smaller part on the old date. | "Slight delay" |
| Say no | Say what they're after, why this wouldn't get it, and what would. | "We'll look into it" when you won't |
| Handle a new request | Say yes to the need. Then show the price: more time, more money, or something else comes out. They choose. | Quietly adding it |
| Admit you don't know | "I don't know. I'll find out by Tuesday." Then do it. | A guess that sounds sure |
| Own a mistake | What we did, who it touched, how it's put right, what stops it next time. | Naming a colleague, or "mistakes were made" |
| Disagree with them | Ask what they've seen that you haven't. Then say what worries you, with a number, and what you'd do. Once they decide, help it work. | Giving in on something unsafe |

Don't let the first sentence soften it so far that they miss it.

## 5. Check before it goes out

- Is every number and date true, with a source you could show?
- Does each promise have a date you control, and did someone agree to it?
- Is there one clear ask, with a name and a day?
- Would you be fine if it were forwarded to their whole company?
- Are there internal notes, other clients or personal details in it?
- Can you cut a third?

Say how sure you are when it matters: "measured", "likely", "a guess".

Write it as a draft. Don't send, post or schedule anything without the user's yes.

## 6. Rehearse the meeting

Play the client. Ask what they'd ask, starting with the one the user hopes won't come up. Follow up twice: "How do you know?" and "What happens if that's wrong?" Give feedback on one thing at a time.

Useful before every meeting: the one thing they must leave with, the decision you need, the three hardest questions with honest answers, and who writes the recap.

## What to tell the user

The draft first, ready to copy. Then what you assumed, any claim you couldn't check, and anything that commits them to something. If the message shouldn't be sent at all, or should be a phone call, say that.
