# Checks and review rules

## Checks by kind of field

| Field | Check in code |
|---|---|
| Any value | The quote is in the document and the value is in the quote |
| ID or reference number | The right label is beside it, and the length or check digit is valid |
| Date | It's a real date, in a sensible range, and in order with the other dates |
| Day and month both 12 or under | Another date on the page shows the format, or a person decides |
| Money | Line items add up, tax adds up, and the currency is on the page |
| Total | The label is the full one for the final amount, not "subtotal", "excl. tax" or "carried forward" |
| Name | It matches a known customer or supplier, allowing for small spelling differences |
| Whole document | All pages are there, it's the expected type, and it isn't a duplicate |

## What goes to a person

Send a document to a person when any of these is true:

- A costly field failed a check or came back null
- The document type wasn't recognised, or pages are missing
- The model still returned something that doesn't fit the schema after the last try

Also send a small random share of documents that passed everything. Without them, you only learn about mistakes your checks already catch.

## Choosing how strict to be

Two numbers pull against each other: wrong values that slip through, and good documents sent to a person for nothing. Show the owner both, measured on real documents, and let them choose. If reviewers get too many false alarms they start approving without looking, which is worse than fewer checks.

## Long documents

Split by section or page when a document is too long to read well in one go, and keep page numbers with each piece. Watch for values that span two pages, such as a table that continues. Join the pieces in code. When two pages give different values for one field, that's a reason for review; don't take the last one.
