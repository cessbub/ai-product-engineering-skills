# The tickets.json format

One object. Leave out a list if it would be empty, except `tickets`.

```json
{
  "call": {
    "client": "Bayside Couriers",
    "date": "2026-09-14",
    "people": [
      {"name": "Tomas", "side": "client", "role": "Depot manager"},
      {"name": "Ines", "side": "us", "role": "Engineer"}
    ]
  },
  "summary": "Two or three sentences: what they need, by when, and the main thing still open.",
  "tickets": [
    {
      "id": "T1",
      "title": "Show the customer a two-hour delivery window",
      "kind": "stated",
      "why": "Customers ring the depot because they don't know when the parcel will arrive.",
      "done_when": [
        "The tracking page shows a two-hour window once the van has left",
        "The window updates if the van runs more than 30 minutes late"
      ],
      "not_included": ["Showing the van on a map"],
      "priority": "now",
      "priority_reason": "Tomas called it the main reason people ring",
      "owner": null,
      "due": "2026-10-30",
      "blocked_by": ["C1", "Q1"],
      "assumptions": ["A1"],
      "evidence": [{"at": "00:14:02", "who": "Tomas", "quote": "they only ring to ask when it's coming"}]
    }
  ],
  "client_todos": [
    {"id": "C1", "what": "Send last month's route files", "who": "Tomas", "due": null,
     "evidence": [{"at": "00:21:40", "who": "Tomas", "quote": "I can dig out the route files"}]}
  ],
  "decisions": [
    {"id": "D1", "decision": "Start with the north depot", "replaces": "Both depots at once, said earlier in the call",
     "evidence": [{"at": "00:31:15", "who": "Tomas", "quote": "let's just do north first"}]}
  ],
  "questions": [
    {"id": "Q1", "question": "Do drivers follow the planned order of stops?", "ask": "Tomas",
     "changes": "Whether we can work out the window from the route file", "if_no_answer": "Assume they do and measure it for a week"}
  ],
  "assumptions": [
    {"id": "A1", "assumption": "Every parcel has a tracking page already", "if_wrong": "We'd have to build one first"}
  ],
  "parked": [
    {"idea": "Van on a live map", "why": "Tomas said it can wait",
     "evidence": [{"at": "00:40:10", "who": "Tomas", "quote": "the map's a nice extra"}]}
  ]
}
```

## Rules the script checks

- Ids start with `T` (tickets), `C` (client to-dos), `D` (decisions), `Q` (questions) or `A` (assumptions), then a number.
- `kind` is `stated` or `implied`. `priority` is `now`, `next` or `later`.
- Dates look like `2026-10-30`. Work them out from the date of the call.
- `blocked_by` means "can't be finished without". It can list tickets, client to-dos and questions. `assumptions` lists assumption ids.
- Tickets, client to-dos, decisions and parked ideas each need evidence. For an `implied` ticket, quote the line that makes the work necessary. If you need something from the client that nobody mentioned, ask for it as a question. Questions can have evidence too, which helps when two people said different things.
- `quote` is copied word for word, including the mistakes. Use `...` to skip words in the middle. Keep it short but long enough to find.
- `at` is the time in the transcript. Leave it out if the transcript has no times.

`why`, `question`, `ask`, `changes`, `if_no_answer` and `if_wrong` can't be empty, because each is what makes its entry useful to someone who wasn't on the call.
