#!/usr/bin/env python3
"""How much of the error budget is used, how fast, and when it runs out. Standard library only.

  error_budget.py days.jsonl --target 99.5 --days 30

Each line: {"day": "2026-03-01", "good": 1990, "total": 2000}
Exits 1 if the budget is used up, or the file has a problem.
"""
import argparse
import datetime
import json
import sys


def whole(v):
    return isinstance(v, int) and not isinstance(v, bool) and 0 <= v < 10 ** 15


def load(path):
    days, bad = {}, []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                r = json.loads(line)
            except (ValueError, RecursionError):
                bad.append(f"line {n}: not valid JSON")
                continue
            if not isinstance(r, dict):
                bad.append(f"line {n}: should be an object")
                continue
            try:
                day = datetime.datetime.strptime(r.get("day"), "%Y-%m-%d").date()
            except (TypeError, ValueError):
                bad.append(f"line {n}: day should look like 2026-03-01")
                continue
            if not whole(r.get("good")) or not whole(r.get("total")) or r["good"] > r["total"]:
                bad.append(f"line {n}: good and total should be whole numbers, with good not above total")
            elif day in days:
                bad.append(f"line {n}: {day} is there twice")
            else:
                days[day] = (r["total"] - r["good"], r["total"])
    if not days and not bad:
        bad.append("the file is empty")
    elif not bad and not sum(t for _, t in days.values()):
        bad.append("there were no requests at all, so there's nothing to work out")
    return days, bad


def share(rows):
    total = sum(t for _, t in rows)
    return sum(b for b, _ in rows) / total if total else 0.0


def span(minutes):
    if minutes < 60:
        return f"{minutes:.0f} minutes"
    return f"{int(minutes // 60)} hours {int(minutes % 60)} minutes"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--target", type=float, required=True, help="the objective in percent, such as 99.5")
    p.add_argument("--days", type=int, default=30, help="the period the objective covers (default 30)")
    a = p.parse_args()
    if not 0 < a.target < 100:
        p.error("--target should be above 0 and below 100. A target of 100 leaves no room for anything.")
    if not 1 <= a.days <= 366:
        p.error("--days should be from 1 to 366")
    try:
        days, bad = load(a.file)
    except (OSError, UnicodeDecodeError) as e:
        print(f"Can't read {a.file}: {e}", file=sys.stderr)
        return 1
    if bad:
        print("Fix these first:\n" + "\n".join(f"  {b}" for b in bad[:30]))
        return 1
    last = max(days)
    first = last - datetime.timedelta(days=a.days - 1)
    window = {d: v for d, v in days.items() if d >= first}
    start = min(window)
    elapsed = (last - start).days + 1
    allowed_share = round(1 - a.target / 100, 10)
    rows = list(window.values())
    failed, total = sum(b for b, _ in rows), sum(t for _, t in rows)
    if not total:
        print("Fix these first:\n  there were no requests in this period")
        return 1
    # Traffic so far, stretched to the whole period, gives the full budget.
    budget = allowed_share * total * a.days / elapsed
    used = failed / budget
    rate = share(rows) / allowed_share
    recent = share([v for d, v in window.items() if d > last - datetime.timedelta(days=3)]) / allowed_share
    print(f"{start} to {last}: {total - failed:,} of {total:,} were good ({(total - failed) / total:.2%}). The aim is {a.target:g}%.")
    print(f"Budget for {a.days} days: about {budget:,.0f} failures, or {span(allowed_share * a.days * 1440)} fully down.")
    print(f"Used: {failed:,} ({used:.0%}), after {elapsed} of {a.days} days.")
    print(f"Speed: {rate:.1f} times what would last the period. The last 3 days: {recent:.1f} times.\n")
    notes = []
    if used >= 1:
        notes.append("The budget is used up. Only fixes should go out until it recovers, unless the owner decides otherwise.")
    elif elapsed < a.days and recent > 1:
        left = (budget - failed) / (recent * allowed_share * total / elapsed)
        if left < a.days - elapsed:
            notes.append(f"At the speed of the last 3 days, it runs out around {last + datetime.timedelta(days=int(left))}.")
    elif recent > 2:
        notes.append("The last 3 days were much worse than the aim. Look at them now.")
    missing = elapsed - len(window)
    if missing:
        notes.append(f"{missing} days have no data. Find out if nothing happened or nothing was measured.")
    if budget < 10:
        notes.append("The budget is only a handful of failures, so one bad moment decides it. Use a longer period, or read each failure.")
    worst = max(window, key=lambda d: (window[d][0], d))
    if failed:
        notes.append(f"Worst day: {worst}, with {window[worst][0]:,} of the {failed:,} failures.")
    print("\n".join(f"- {n}" for n in notes))
    return 1 if used >= 1 else 0


if __name__ == "__main__":
    sys.exit(main())
