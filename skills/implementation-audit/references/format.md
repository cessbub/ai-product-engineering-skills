# The audit.json format

```json
{
  "project": "Parcel tracker",
  "sources": ["docs/prd.md"],
  "requirements": [
    {
      "id": "R1",
      "source": "docs/prd.md",
      "text": "Customers can change the delivery day until 8pm the night before",
      "status": "different",
      "evidence": [{"file": "src/reschedule.ts", "line": 14, "code": "if (now.getHours() < 18)"}],
      "proof": {"how": "ran", "what": "Asked for a change at 19:00 and got \"too late\""},
      "gap": "The cut-off is 6pm",
      "user_effect": "Customers who try after work are refused",
      "fix": "Change 18 to 20 and add a test at 19:59 and 20:00"
    },
    {
      "id": "R2",
      "source": "docs/prd.md",
      "text": "Drivers get a message when a stop is added",
      "status": "missing",
      "searched": ["notify", "message", "driver", "sendSms"],
      "gap": "Nothing sends a message",
      "user_effect": "Drivers find out when they check the list",
      "fix": "Send one from addStop, using the existing SMS client"
    }
  ],
  "extras": [
    {
      "what": "Parcels over 20 kg are moved to the end of the route",
      "evidence": [{"file": "src/route.ts", "line": 31, "code": "heavyLast(stops)"}],
      "question": "Did the client ask for this? It makes some customers wait longer."
    }
  ],
  "not_checked": ["The live SMS provider"]
}
```

## Rules the script checks

- `text` is copied word for word from `source`. Use `...` to skip words in the middle.
- `source` is a file in the repo, or a path from where you run the script.
- `status` is `met`, `unproven`, `partly`, `different`, `missing` or `unclear`.
- `proof` has `how`, which is `ran`, `test` or `read`, and `what` you did and saw. `met` needs evidence and a proof that is `ran` or `test`. For `test`, name the test file in `what`, and only use it when you ran it and it passed. Use `read` only with another status.
- `partly` and `different` need evidence. `missing` needs `searched`, the words you really searched for, and can have evidence when the code exists and nothing uses it.
- Everything except `met` needs a `gap`. `partly`, `different` and `missing` also need `user_effect` and `fix`.
- `code` is copied from the file, from within three lines of `line`.
- For something found by running the app and not in one place in the code, use the file where it starts.

If the source is a PDF, a web page or a Word file, save its text as a `.txt` or `.md` file first and use that.
