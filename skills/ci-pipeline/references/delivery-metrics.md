# Measuring delivery with DORA metrics

DORA is a research programme on how well teams deliver software. It now uses five measures. Older articles list four, and call the third one "time to restore".

| Measure | Question | How to count it |
|---|---|---|
| Change lead time | How long from commit to live? | Commit time to release time, the middle value |
| Deployment frequency | How often do you release? | Releases to production per week |
| Failed deployment recovery time | How long to recover when a release breaks something? | Release to working again, the middle value |
| Change fail rate | How many releases need a quick repair? | Releases that needed a rollback or urgent fix, out of all |
| Deployment rework rate | How many releases weren't planned, and fix something users hit? | Unplanned repair releases, out of all |

The first three are about speed, and the last two about stability. Read them together. Fast and breaking isn't good, and neither is stable because nothing ships.

## Work them out

One line for each release to production:

```json
{"id": "r41", "first_commit": "2026-03-02T09:10:00Z", "deployed": "2026-03-02T15:40:00Z", "failed": false, "unplanned": false}
{"id": "r42", "first_commit": "2026-03-03T10:00:00Z", "deployed": "2026-03-05T11:00:00Z", "failed": true, "restored": "2026-03-05T11:50:00Z", "unplanned": false}
{"id": "r43", "first_commit": "2026-03-05T12:10:00Z", "deployed": "2026-03-05T14:10:00Z", "failed": false, "unplanned": true}
```

```bash
python3 <skill-folder>/scripts/delivery_metrics.py releases.jsonl --from 2026-03-01 --to 2026-03-31
```

Give the whole period. Without it, the script counts from the first release to the last, and a quiet month looks busier than it was.

Get the times from the CI service and git. Mark `failed` and `unplanned` from the incident notes, and ask the team where those are missing.

## Use them well

- Compare a team with itself three months ago. Comparing teams makes people game the numbers.
- Never use them to judge one person.
- Look for the slowest part: waiting for review, slow tests, or a weekly release day. Then change one thing.
- A team of one can measure these too. The useful one is lead time, because it shows work that's finished and not live.
- Smaller changes usually improve all five.
- They say nothing about whether you built the right thing. Use `product-metrics` for that.
- Prompt and model changes are releases. Count them.
