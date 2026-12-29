# Format for compare_costs.py

```json
{
  "months": 24,
  "currency": "EUR",
  "options": [
    {
      "id": "buy",
      "name": "Buy a scheduling tool",
      "benefit_starts_month": 2,
      "one_off": [
        {"what": "Setup and training", "low": 2000, "high": 4000, "basis": "quote", "source": "Supplier's offer, 3 March"}
      ],
      "monthly": [
        {"what": "Licence for 12 people", "low": 240, "high": 240, "basis": "quote", "source": "Price page, read 3 March"}
      ],
      "benefits_monthly": [
        {"what": "Fewer empty appointments", "kind": "money", "low": 400, "high": 900, "basis": "measured", "source": "Bookings export, February"},
        {"what": "Reception time", "kind": "time", "low": 300, "high": 500, "basis": "said", "source": "Practice manager"}
      ]
    },
    {
      "id": "build",
      "name": "Build our own",
      "benefit_starts_month": 5,
      "one_off": [
        {"what": "Design, building and testing", "low": 14000, "high": 26000, "basis": "guess", "source": "Two similar projects"}
      ],
      "monthly": [
        {"what": "Hosting and upkeep", "low": 300, "high": 700, "basis": "guess", "source": "Two similar projects"}
      ],
      "benefits_monthly": [
        {"what": "Fewer empty appointments", "kind": "money", "low": 500, "high": 1100, "basis": "guess", "source": "The bought tool's figure, plus our own rules"}
      ]
    }
  ]
}
```

| Field | Notes |
|---|---|
| Every amount | A change from today, as a positive number |
| `basis` | `measured`, `quote`, `said` or `guess`. A guess needs a range. |
| `kind` | `money` if cash changes. `time` if hours are freed and nobody has said what happens with them. |
| `benefit_starts_month` | The first month people are really using it. Month 1 is the first. |
| `monthly` | Counted from month 1, since licences and hosting usually start before the benefit |

"Do nothing" is added for you, as zero. If waiting costs extra, add it yourself with the id `nothing` and put the extra cost under `monthly`.
