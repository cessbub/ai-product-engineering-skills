# From a decision to something the app records

A made-up receipt app. People photograph a receipt and an AI fills in the shop, the date and the amount. It launches in three weeks, and nothing is recorded yet.

## 1. The decision

"In six weeks, do we keep paying for the AI step, change it, or go back to typing?" The product owner decides, on 15 June.

## 2. The numbers

| Metric | Counts | Today | Aim | Warning number |
|---|---|---|---|---|
| Receipts finished without a correction | Receipts saved with no field changed, out of all receipts started | Not measured yet | 70% | Receipts the accountant corrects later: 6 of the last 100, counted by hand, 2 May |
| Time to finish | Seconds from photo to saved, the middle value | 48, timed by hand on 20 receipts, 2 May | Under 20 | Share of receipts given up on |

## 3. What the app has to record

| Event | Fires when | Details sent with it | Sent from | Feeds |
|---|---|---|---|---|
| `receipt_started` | The photo is chosen | receipt ID, person ID | App | Both, and giving up |
| `receipt_read` | The AI's answer arrives | receipt ID, model and prompt version, seconds, fields left empty | Server | Time |
| `field_corrected` | A person changes a filled-in value and leaves the field | receipt ID, field name, not the value | App | Corrections |
| `receipt_corrected_later` | Someone changes a saved receipt | receipt ID, field name, role of the person | Server | Warning number |
| `receipt_saved` | The server has stored it, not when the button is tapped | receipt ID, number of fields corrected | Server | Both |

Three choices in there matter:

- `receipt_saved` comes from the server. Sent from the app, it would count taps that failed.
- Amounts and shop names aren't sent. The metric doesn't need them, and they'd be personal data in another system.
- The model and prompt version go along, so a drop can be traced to a change.

## 4. Test it before launch

On the test version, finish one receipt, give one up, correct one, lose the connection on one, and tap save twice on one. Then compare: five started, four or fewer saved, and the same number of saved events as rows in the database. Saving twice gave two events and one row, so the event now carries the receipt ID and is counted once.

## 5. The verdict, agreed before launch

- Look on 15 June, with at least 200 receipts from 30 people.
- Keep: 70% or more without a correction, and the accountant corrects no more than about 6 in 100.
- Change: between 50% and 70%. Read the corrected ones first.
- Stop: under 50%, or the accountant corrects more than 10 in 100.
- Fewer than 200 receipts: no verdict. Report the counts, and talk to ten people.
