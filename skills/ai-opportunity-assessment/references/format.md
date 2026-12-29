# The opportunities.json format

```json
{
  "client": "Bayside Couriers",
  "opportunities": [
    {
      "id": "O1",
      "name": "Sort delivery complaints by type",
      "work_today": "Two people read each complaint email and pick one of nine types",
      "pain": "Urgent ones wait behind the rest until the afternoon",
      "evidence": ["Tomas, 14 September: \"the angry ones sit there till lunch\""],
      "approach": "ai",
      "why_this_approach": "Complaints are free text, and customers rarely name the problem",
      "ready": {
        "data_available": "yes",
        "allowed": "unknown",
        "checkable": "yes",
        "mistakes_caught": "yes",
        "owner": "yes"
      },
      "ready_notes": "Ask whether customer emails may go to an outside model",
      "volume_per_month": {"low": 800, "high": 1100, "basis": "measured", "source": "Help desk report, August"},
      "minutes_each": {"low": 2, "high": 4, "basis": "said", "source": "Tomas"},
      "share_handled": {"low": 0.6, "high": 0.8, "basis": "guess", "source": "To be tested on 20 real emails"},
      "check_minutes_each": {"low": 0.2, "high": 0.5, "basis": "guess", "source": "A glance at each one"},
      "other_view": {
        "minutes_each": {"low": 5, "high": 6, "basis": "said", "source": "Night shift lead"}
      },
      "other_value": "Urgent complaints get answered in the morning",
      "if_wrong": "A complaint goes to the wrong person and waits a day",
      "first_test": "Sort 20 past emails and compare with the type staff chose",
      "effort": "weeks"
    }
  ]
}
```

## Fields

- `approach` is `stop`, `process`, `rules`, `buy` or `ai`.
- `uses_ai` is `true` for a bought product that uses AI. Leave it out otherwise.
- `ready` is needed for `ai`, and for anything with `uses_ai`. Each answer is `yes`, `no` or `unknown`. If any answer isn't `yes`, explain it in `ready_notes`.
- Each number has a `low`, a `high`, a `basis` (`measured`, `said` or `guess`) and a `source`. A `guess` has to be a range. An exact count, such as nine reports a week, can use the same figure for both ends.
- `share_handled` is the part of the work that no longer needs doing by hand, from 0 to 1.
- `check_minutes_each` is the time a person spends checking each result, spread over all of them. For work with a real cost when it's wrong, it's rarely zero.
- `effort` is `days`, `weeks` or `months`. It's a rough size and not a quote.
- `first_test` is needed for AI ideas, unless one of the `ready` answers is `no`.
- `other_view` holds a second version of any number, for when two people disagree. The script works out the hours both ways.
- If you don't know a number, leave out the whole field. The script then lists the idea as "can't size yet" and says what's missing.

## The sum

Low hours a month = low volume x (low minutes x low share - high checking) / 60. The high figure swaps each end. A figure below zero means checking takes longer than doing the work.
