# Format for rank.py

```json
{
  "goal": "Fewer missed appointments by June",
  "reach_period": "a month",
  "capacity_weeks": 8,
  "items": [
    {
      "id": "P1",
      "name": "Patients can move an appointment by text",
      "reach": {"low": 300, "high": 420, "source": "Bookings export, February"},
      "impact": 2,
      "impact_why": "9 of 14 patients we called had tried to move it",
      "confidence": 80,
      "confidence_why": "Interviews and the export agree",
      "effort_weeks": {"low": 2, "high": 4, "source": "Ines, who'd build it"},
      "moscow": "must"
    },
    {
      "id": "P2",
      "name": "Reminder the day before",
      "reach": {"low": 1100, "high": 1300, "source": "Bookings export, February"},
      "impact": 1,
      "impact_why": "Two clinics nearby said it helped them",
      "confidence": 50,
      "confidence_why": "We have no numbers of our own",
      "effort_weeks": {"low": 1, "high": 1.5, "source": "Ines, who'd build it"},
      "moscow": "should",
      "needs": ["P1"]
    }
  ]
}
```

| Field | Notes |
|---|---|
| `reach_period` | The same for every item, or the scores can't be compared |
| `capacity_weeks` | Person-weeks you have. Leave it out if there's no date. |
| `impact` | 3, 2, 1, 0.5 or 0.25 |
| `confidence` | From 50 to 100 |
| `effort_weeks` | Design, building, testing and release, for everyone |
| `moscow` | `must`, `should`, `could` or `wont`. Optional, but give it to all items or none. |
| `needs` | Items that have to be finished first. Optional. |
