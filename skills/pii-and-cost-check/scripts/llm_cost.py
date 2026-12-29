#!/usr/bin/env python3
"""Work out LLM cost and waiting time per document from real calls. Standard library only.

  llm_cost.py calls.jsonl prices.json --docs-per-month 1500

calls.jsonl, one line per model call, failed calls and retries included:
  {"doc": "inv-001", "model": "model-name", "input_tokens": 5200, "output_tokens": 640, "seconds": 4.1}

"seconds" is optional. Calls for one document are added up, as if they ran one after another.

prices.json, per million tokens, copied from the provider's pricing page:
  {"model-name": {"input": 1.0, "output": 5.0, "source": "https://...", "checked": "2026-12-29"}}
"""
import argparse
import datetime
import json
import math
import sys
from collections import defaultdict


def number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0


def at_share(values, share):
    """The time that this share of documents finished within."""
    return sorted(values)[max(0, math.ceil(share * len(values)) - 1)]


def main():
    p = argparse.ArgumentParser(description="Work out LLM cost per document.")
    p.add_argument("calls")
    p.add_argument("prices")
    p.add_argument("--docs-per-month", type=int)
    a = p.parse_args()

    try:
        with open(a.prices, encoding="utf-8") as f:
            prices = json.load(f)
        with open(a.calls, encoding="utf-8") as f:
            lines = f.read().split("\n")
    except json.JSONDecodeError as e:
        sys.exit(f"{a.prices} is not valid JSON: line {e.lineno}, {e.msg}")
    except (OSError, UnicodeDecodeError) as e:
        sys.exit(f"Can't read a file: {e}")
    if not isinstance(prices, dict) or not all(isinstance(p, dict) for p in prices.values()):
        sys.exit(f"{a.prices} should hold one entry per model, as shown in the help")

    docs, waits, bad = defaultdict(list), defaultdict(list), []
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            c = json.loads(line)
        except json.JSONDecodeError as e:
            bad.append(f"line {n}: not valid JSON ({e.msg})")
            continue
        if not isinstance(c, dict) or not isinstance(c.get("doc"), str) or not c["doc"]:
            bad.append(f'line {n}: needs a "doc" in text')
            continue
        if c.get("seconds") is not None and not number(c["seconds"]):
            bad.append(f"line {n}: seconds should be a number")
            continue
        waits[c["doc"]].append(c.get("seconds"))
        price = prices.get(c["model"]) if isinstance(c.get("model"), str) else None
        if not (number(c.get("input_tokens")) and number(c.get("output_tokens"))):
            bad.append(f"line {n}: needs input_tokens and output_tokens")
        elif not price or not (number(price.get("input")) and number(price.get("output"))):
            bad.append(f"line {n}: no price for {c.get('model')}")
        else:
            cost = (c["input_tokens"] * price["input"] + c["output_tokens"] * price["output"]) / 1e6
            docs[c["doc"]].append(cost)
    for name, price in prices.items():
        if not isinstance(price.get("source"), str) or not isinstance(price.get("checked"), str) or not price["source"]:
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
    timed = [sum(v) for v in waits.values() if None not in v]
    if timed:
        print(f"Time per document: half within {at_share(timed, 0.5):.1f}s, 95% within {at_share(timed, 0.95):.1f}s, slowest {max(timed):.1f}s")
        if len(timed) < 20:
            print("The 95% figure needs 20 or more documents to mean much.")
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
