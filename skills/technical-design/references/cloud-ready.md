# Is it ready for the cloud?

The Twelve-Factor App is a list from Heroku about apps that are easy to deploy, move and scale. It's from around 2011, and most of it holds up. Use it to check an app, and skip what doesn't fit.

| Factor | In plain words | Quick check |
|---|---|---|
| 1. Codebase | One repo for one app, released to many places | Is production built from the same repo as test? |
| 2. Dependencies | Everything it needs is listed, with versions | Does it start on a clean machine? |
| 3. Config | Settings and secrets come from outside the code | Could you publish the repo today? |
| 4. Backing services | Databases and queues are swapped by changing a setting | Can test use another database with no code change? |
| 5. Build, release, run | Build once, add settings, then run. Never edit a running copy. | Can you go back to the last release? |
| 6. Processes | It keeps nothing important in memory or on its own disk | What's lost if it restarts now? |
| 7. Port binding | It serves requests by itself | Does one command start it? |
| 8. Concurrency | Grow by running more copies | Do two copies step on each other? |
| 9. Disposability | It starts fast and stops cleanly | What happens to the job it was doing? |
| 10. Dev and production alike | The same kind of database, small gaps in time | Is it SQLite here and Postgres there? |
| 11. Logs | It writes events out, and something else keeps them | Can you read yesterday's logs after a restart? |
| 12. Admin tasks | One-off jobs run from the same code, in the same place | Is anyone running scripts from a laptop? |

Numbers 3, 6, 9 and 10 cause the most trouble. On serverless platforms, 7 and 8 are done for you, and 6 matters even more.

It says little about sign-in, monitoring, or model calls. For those, use `security-check`, `production-watch` and `ai-approach`.
