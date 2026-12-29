# Progress

Updated: 2026-12-18
Goal: stop working out late fees by hand
Stage: AI engineering
Next step: Export the fees to a CSV file for the accountant
Waiting on: nothing

## Done

- Fees are 2% of the hire price for each day late, up to 50 pounds. Proof: `tests/fees.test.ts`
- Reply sorting has evals and passes them. Proof: `evals/replies.jsonl`
- All tests pass

## Decided

- 2026-12-10: Fees stop at 50 pounds, because Bea said more would lose customers

## Assumed

- The day of return counts as late
