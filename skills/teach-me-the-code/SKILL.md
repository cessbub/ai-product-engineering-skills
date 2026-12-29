---
name: teach-me-the-code
description: Use this when someone wants to understand, be quizzed on, or be able to explain code they own, such as an app built with AI, before an interview, demo or handover.
---

# Teach me the code

By the end, the person can explain how it works, why it was built this way, and what breaks, without you.

Reading a clear explanation feels like learning, and mostly it isn't. People find out what they know when they have to predict or explain something. So explain a little, then make them do some of the work.

## When to use this

Use this for "teach me this codebase", "explain how this works, I built it with Claude", "quiz me on my project", "help me prepare to talk about this in an interview", "I need to be able to debug this myself", "walk me through this repo", or before someone takes over, presents or goes on call for a system. Works one step at a time and checks understanding instead of handing over a long document. For a quick answer about one function, just answer it.

## 1. Set the goal

Find out two things, from what they've said if you can: what they need to be able to do (fix it at 2am, present it, answer an interviewer, change one part), and what they know already. Then say what you'll cover and how long it'll take in steps.

Read the code before teaching any of it. Run it if you can. Read the README, decision notes and commit history for the reasons behind it.

## 2. Give the map

In a few lines: what goes in, what comes out, and the three to five parts in between, each with its file. Use a small diagram if the parts branch. Leave everything else for later.

## 3. Follow one real case

Pick one real input, such as one invoice or one click, and follow it from start to finish through the actual files. Show the few lines that matter at each stop, with file and line. Show the real data at that point by running it, since a value they can see beats a description of one.

Use their level of words. Explain a term the first time, in one sentence, and skip what they know.

## 4. Ask before you tell

At each stop, ask one question and wait for the answer. One at a time, because five questions at once is a form to fill in. Useful kinds:

- Predict: "The file is empty. What gets saved?"
- Locate: "Finance says a total is wrong. Which file do you open first?"
- Why: "Why is the marker saved after the rows and not before?"
- Break it: "What happens if this runs twice at the same moment?"
- Change it: "They want a second currency. What has to change?"

Then run it and look at the result together where possible. The code settles it, so neither of you has to be believed.

When they answer:

- Right: say what made it right, briefly, and make the next one harder.
- Partly right: say which part holds, and ask about the part that doesn't.
- Wrong: say so plainly, show the line or the result that shows it, and ask a smaller question about the same thing. Don't soften it into "almost" when it wasn't.
- "I don't know": give a hint first, then the answer, and come back to it later.

Come back to missed ideas after a few steps, worded differently. If they ask for the answer, give it.

## 5. Explain the decisions honestly

For each choice that matters, cover what was chosen, what else was possible, and what it costs. Say where the reason comes from:

- written down: name the note or commit
- worked out: "I think it's because..., the repo doesn't say"

Never invent a reason and present it as the team's. If a choice looks like a mistake, say so and ask what they'd do.

If AI wrote the code and nobody chose it on purpose, tell them. "It came out that way and I haven't changed it because..." is an answer they can defend. A made-up reason falls apart at the second question.

## 6. Practise for the real situation

For an interview or a presentation, play the other side: ask, then follow up twice on whatever they say, as a careful engineer would. "How do you know?" "What would you do with ten times the traffic?" "What's the worst bug left in it?"

Give feedback on one thing at a time: what was clear, and what an expert would doubt. Help them say what they did, what AI did and what they'd change. Don't write lines for them that claim work or results that aren't true. For stories about their own work, `client-communication` has the STAR method.

For taking over or going on call, use drills: break something in a copy, give them the symptom, and let them find it. Put it back afterwards.

If they'd rather talk it through alone, be the rubber duck. They explain the code line by line, and you only ask "what does this line do?" and "how do you know?". Note where they slow down, and go back there together afterwards.

## 7. Finish with what they can do

Ask them to explain the whole thing in their own words, in about a minute. Then save `learning-notes.md`:

```markdown
# [Project]: what I can explain

## In my words
[Their explanation, lightly tidied. Keep their words.]

## Solid
[What they explained or predicted without help]

## Shaky
[What they missed, the right answer, and the file and line]

## Next
[Two or three things to try alone, each under 15 minutes]
```

Be honest in "Solid". Only what they showed goes there, and what you explained doesn't count.

## Pace

- Keep each message short enough to read in under a minute.
- One idea, one question, then stop.
- Say where they are: "Stop 3 of 5".
- If they're tired or it isn't working, change the approach: a drawing, a comparison, or running it and changing a value.
- If they're short of time, skip to the one thing they'd be asked about most, and save the notes with what's left.
- If they only want a written explanation, write one and add three questions at the end.
