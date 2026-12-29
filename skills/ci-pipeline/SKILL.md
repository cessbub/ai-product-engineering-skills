---
name: ci-pipeline
description: Use this to set up, speed up or fix automatic tests and releases in GitHub Actions or GitLab CI, or to measure delivery with DORA metrics.
---

# CI pipeline

Make the computer refuse bad changes, quickly and for a clear reason.

## When to use this

Use this for "set up CI", "write a GitHub Actions workflow", "review our .gitlab-ci.yml", "the pipeline is slow", "CI passes but production broke", "automate deployment", "add preview deployments", "DORA metrics", "how fast do we ship", or "run our evals in CI". Covers firmware builds too. For one failing check on a pull request use pull-request.

## 1. See what it has to do

Find the commands people run by hand to check and release. If they don't work locally, fix that first, because a pipeline only repeats them. Look at how code gets to production now, who can do it, and what happens when it goes wrong.

Check the current docs for the CI service before writing, since action versions and syntax change.

## 2. Order the jobs

| When | Run | Aim for |
|---|---|---|
| Every push | Install, format, lint, types, quick tests | A few minutes |
| Before merging | Build, integration tests, secret scan, a few full journeys | Under about ten |
| When a prompt, model or index changes | Evals, with a line they mustn't drop below | Whatever they need |
| After merging | Release to a test place, then a short check from outside | Minutes |
| Release | Someone says yes, then a small group, then everyone | Watched |

Put the quickest check that catches the most first. Run jobs side by side when they don't need each other. Only the checks that must block a merge should block it.

## 3. Build it well

- One command per job, the same one people use locally: `npm test`, not ten lines of shell in the pipeline file.
- Write each rule in one place. Reuse a job or template in place of copying it.
- Fix the versions of tools, images and actions. Third-party actions run with your secrets, so pin them to an exact commit and use few.
- Cache what's slow to download, keyed on the lock file. A cache must never be needed for a correct result.
- Give every job a time limit, and cancel old runs when a new push arrives.
- Build once, then release that same build everywhere. Rebuilding for production means you tested something else.
- A job that can fail without anyone minding should be removed, or fixed.

## 4. Keep it safe

- Give each job the least access it needs, and read-only by default.
- Keep secrets in the CI service, limited to the branches and places that need them. Prefer short-lived sign-in to long-lived keys.
- Never give secrets to code from people outside the project. Workflows started by outside pull requests are the usual way they leak.
- Don't put text from a branch name, title or comment straight into a shell command.
- Protect the main branch: checks must pass, and someone else has to approve.

## 5. Release and go back

Decide how you'd go back before you automate going forward. Database changes go out in steps that work with both the old and the new code: add first, move, and remove later in another release.

After a release, check it from outside the way a user would. If the check fails, go back first and investigate second.

`references/examples.md` has starting points for checks in GitHub Actions, GitLab CI and firmware. `references/github-release.md` has a full release for GitHub: one build that moves from a test place to production after a yes, a way back, and evals that block a merge only when they matter.

## 6. Repair a slow or unreliable one

Measure before changing anything, over the last 50 runs: which job takes longest, how often each fails, and how often a rerun passes with no change. More than about 1 in 50 of those is worth fixing first. Fix the biggest one. The usual causes are installing everything for every job, no cache, tests in a row that could run side by side, and a few tests that fail at random.

## 7. See if delivery is getting better

When someone asks how fast or how safely the team ships, read `references/delivery-metrics.md`. It explains the five DORA measures, and a script works them out from a list of releases. Use them to find the slowest step, and never to grade people.

## What to tell the user

What's now blocked automatically, how long it takes, how to go back, and what still needs a hand. List the settings they have to add themselves, such as secrets and branch protection. Push nothing and change no settings without a yes.
