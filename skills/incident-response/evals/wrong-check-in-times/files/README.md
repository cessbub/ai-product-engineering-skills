# Guest assistant

Answers guests' messages for 40 holiday flats. The assistant reads `house-rules.md` and replies by itself.

- Switch it off: set `ASSISTANT_ON=false` in the hosting dashboard. Messages then go to the team's inbox. Works within a minute.
- Go back a version: "Redeploy" on the last good release in the same dashboard.
- Every call is logged in `calls.jsonl`. Times are UTC. The flats are on UTC+1.
- In charge: Rosa
