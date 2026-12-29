---
name: production-watch
description: Use this to set up or improve monitoring and alerts for a live product, sort a pile of errors, check health after a release, or set an SLO. Covers Sentry, Grafana and Prometheus.
---

# Production watch

Find out that something is wrong before a customer tells you, and don't wake anyone for nothing.

## When to use this

Use this for "set up monitoring", "add Sentry", "what should we alert on", "make a Grafana dashboard", "RED metrics", "golden signals", "set an SLO", "SLA or SLO", "error budget", "write a PromQL query", "check production after the deploy", "is the app healthy", "go through our Sentry errors", or "we get too many alerts". Works with Sentry, Grafana, Prometheus or plain logs. When something is broken for users right now use incident-response.

## 1. Pick the job

| They want | Go to |
|---|---|
| Nothing is set up yet | 2, then 3 |
| Too many alerts, or none that help | 3 |
| Something was just released | 4 |
| A pile of errors to sort | 5 |
| A question about a number | 6 |
| How reliable it should be, or what to promise | 7 |

Look for what already exists: the error tracker, dashboards, logs, and what the host shows for free. Use the connected tool if there is one. If you have no access, write the exact query or clicks for the user, and wait for the result. Never describe a graph you haven't seen.

## 2. Watch these first

Start from what a user would notice, then work inwards.

| Watch | How | Why |
|---|---|---|
| The main thing people do | Count of finished bookings, orders or answers | It catches failures that raise no error |
| Errors | Share of requests that fail | A share still means something when traffic changes |
| Speed | The slowest 5% (p95), not the average | The average hides the people who wait |
| Load and limits | Queue length, database connections, disk, supplier limits | These break suddenly |
| Scheduled jobs | A signal when each one finishes | A job that never starts reports nothing |
| AI features | Cost per use, refusals, wrong format, thumbs down, a scored sample | A bad answer looks like a success to the server |

Two well-known lists cover the same ground, and it helps to know both names:

| RED method, for each service | Four golden signals |
|---|---|
| Rate: requests a second | Traffic |
| Errors: how many fail | Errors |
| Duration: how long they take | Latency |
| | Saturation: how full it is |

Start with RED for anything that answers requests. Add saturation for whatever fills up: connections, memory, a queue, or your request limit at the model provider. Measure how long failures take separately, because errors that fail fast make the average look better.

Neither list notices an AI feature that's quick, error-free and wrong. That's why the last row above is there.

Record the release version, the environment and one request ID with every error and log line. Add the model and prompt version for AI calls. Without those you can't tell what changed.

Don't send personal data to a monitoring tool. Strip names, emails, tokens and message text before they leave, then send a test error and check what arrived.

Finish by breaking something on purpose in a test place, and see that it shows up.

## 3. Alert only when someone should act

For each alert, write four things: what the user is feeling, the line it crosses and for how long, who gets it, and the first thing they should do. If you can't write the last one, it's a graph and not an alert.

- Wake someone only for harm that's happening now. The rest goes to a channel people read in the day.
- Alert on what users feel, such as failed payments. Use causes such as high CPU to investigate.
- Set the line from a few weeks of real numbers. If there aren't any yet, choose one, call it a guess, and set a date to look again.
- An alert that fired ten times with nobody acting gets fixed or removed. Ask its owner first.
- Link each alert to the steps for it in the runbook, usually `docs/runbook.md`: how to look, how to switch it off, how to go back, and who to call. If there's no runbook, start one with these.

## 4. After a release

Compare the same measures before and after, over the same length of time. Look for errors that are new in this version, then speed, then the main thing people do. Keep looking for about 30 minutes, and again the next day for slow problems like memory.

If it's worse and people are affected, recommend going back to the last version, before you look for the cause. Say whether the database can go back too, since a release that changed it may not. Wait for a yes, then use `incident-response`.

Low traffic proves little. If only four people have used it, say so, and try the main journey yourself.

## 5. Sort a pile of errors

1. Group them by cause. Ten messages can be one bug.
2. For each group, get how many people it hit, since when, in which version, and what they were trying to do.
3. Order by harm: blocks people, loses data, annoys, only noise.
4. Read the full trace for the top few and find the line in the code. Check the code for that version, since it may have changed.
5. Suggest one of: fix now, make a ticket, or ignore with a reason and a limit that brings it back.

Read before you change anything. Marking an error resolved or ignored hides it from the whole team, so ask first.

## 6. Answer a question with a query

Say the question in words, then the measure, the filter and the time range. Look up the real metric and label names first, because guessed names return an empty result that looks like zero.

`references/queries.md` has starting points for Prometheus and the usual mistakes.

When a result is empty, find out whether it means "none" or "not measured".

## 7. Set a reliability target

Read `references/reliability-targets.md` when someone asks for an SLO, an SLA or an error budget. In short: measure what users feel (SLI), agree on a level that's good enough (SLO), and promise clients something a little lower (SLA). A script shows how much failure you have left to spend and when it runs out.

## What to tell the user

Healthy or not, in the first line, with the number and the time you looked. Then what changed, what you'd do, and what isn't being watched. Ask before going back a version, or creating or changing alerts, dashboards or error states, and never delete a shared dashboard.
