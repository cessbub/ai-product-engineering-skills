# Format for compare_setups.py

One JSON object per line. Each setup needs a line for every case.

```json
{"id": "m01", "setup": "small", "right": true, "cost": 0.0004, "seconds": 0.8, "sure": true}
{"id": "m02", "setup": "small", "right": false, "cost": 0.0005, "seconds": 0.9, "sure": false}
{"id": "m03", "setup": "small", "right": false, "cost": 0.0004, "seconds": 0.7, "sure": true}
{"id": "m01", "setup": "large", "right": true, "cost": 0.0061, "seconds": 2.9}
{"id": "m02", "setup": "large", "right": true, "cost": 0.0078, "seconds": 3.4}
{"id": "m03", "setup": "large", "right": true, "cost": 0.0066, "seconds": 3.1}
```

| Field | Notes |
|---|---|
| `setup` | Any name: a model, a prompt version, plain code, or today's process |
| `right` | Judged against an answer a person agreed on, the same way for every setup |
| `cost` | For the whole case, retries included. Work it out from the usage the API returned and today's price. Use one currency. |
| `seconds` | From the request to a usable answer |
| `sure` | Only needed on the first setup of a cascade. False means the check sends the case on. |

Include a plain setup, such as rules in code, as one of the setups. It's the one to beat.
