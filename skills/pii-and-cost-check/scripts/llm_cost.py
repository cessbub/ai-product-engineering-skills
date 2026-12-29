#!/usr/bin/env python3
"""Work out LLM cost per document from real token counts. Standard library only.

  llm_cost.py calls.jsonl prices.json --docs-per-month 1500

calls.jsonl, one line per model call, failed calls and retries included:
  {"doc": "inv-001", "model": "model-name", "input_tokens": 5200, "output_tokens": 640}

prices.json, per million tokens, copied from the provider's pricing page:
  {"model-name": {"input": 1.0, "output": 5.0, "source": "https://...", "checked": "2026-12-29"}}
"""
import argparse
import datetime
import json
import sys
from collections import defaultdict


def number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0


def main():
    p = argparse.ArgumentParser(description="Work out LLM cost per document.")
    p.add_argument("calls")
    p.add_argument("prices")
    p.add_argument("--docs-per-month", type=int)
    a = p.parse_args()

    with open(a.prices, encoding="utf-8") as f:
        prices = json.load(f)
    docs, bad = defaultdict(list), []
    with open(a.calls, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            c = json.loads(line)
            price = prices.get(c.get("model"))
            if not c.get("doc"):
                bad.append(f"line {n}: no doc")
            elif not (number(c.get("input_tokens")) and number(c.get("output_tokens"))):
                bad.append(f"line {n}: needs input_tokens and output_tokens")
            elif not price or not (number(price.get("input")) and number(price.get("output"))):
                bad.append(f"line {n}: no price for {c.get('model')}")
            else:
                cost = (c["input_tokens"] * price["input"] + c["output_tokens"] * price["output"]) / 1e6
                docs[c["doc"]].append(cost)
    for name, price in prices.items():
        if not price.get("source") or not price.get("checked"):
            bad.append(f"{name}: add the source link and the date you checked the price")
        elif price.get("input") == 0 and price.get("output") == 0:
            bad.append(f"{name}: both prices are 0")
    if bad or not docs:
        sys.exit("Fix these first:\n  " + "\n  ".join(bad or ["there are no calls"]))

    totals = {d: sum(v) for d, v in docs.items()}
    calls = sum(len(v) for v in docs.values())
    average = sum(totals.values()) / len(totals)
    top = max(totals, key=totals.get)
    print(f"Documents: {len(totals)}, model calls: {calls} ({calls / len(totals):.1f} per document)")
    print(f"Average per document: ${average:.4f}")
    print(f"Most expensive: ${totals[top]:.4f} ({top}, {len(docs[top])} calls)")
    if a.docs_per_month:
        print(f"Per month at {a.docs_per_month:,} documents: ${average * a.docs_per_month:,.2f}")
        print(f"If every document cost as much as the most expensive: ${totals[top] * a.docs_per_month:,.2f}")
    if len(totals) < 10:
        print(f"Only {len(totals)} documents measured, so treat this as a rough figure.")
    for name, price in prices.items():
        try:
            age = (datetime.date.today() - datetime.date.fromisoformat(price["checked"])).days
        except ValueError:
            sys.exit(f"{name}: checked should look like 2026-12-29")
        print(f"Price for {name} checked {price['checked']}" + (", over 30 days ago. Check it again." if age > 30 else ""))
    print("Model calls only. Add OCR, hosting, storage and review time.")


if __name__ == "__main__":
    main()
