#!/usr/bin/env python3
"""The five DORA delivery measures, from a list of releases. Standard library only.

  delivery_metrics.py releases.jsonl

Each line: {"id": "r1", "first_commit": "2026-03-02T09:10:00Z", "deployed": "2026-03-02T15:40:00Z",
            "failed": true, "restored": "2026-03-02T16:10:00Z", "unplanned": false}
"restored" is only for failed releases that work again. Exits 1 if the file has a problem.
"""
import argparse
import datetime
import json
import statistics
import sys


def when(text):
    """A time with a zone, or None. Python 3.9 can't read a final Z by itself."""
    if not isinstance(text, str):
        return None
    try:
        t = datetime.datetime.fromisoformat(text[:-1] + "+00:00" if text.endswith("Z") else text)
        return t.astimezone(datetime.timezone.utc) if t.tzinfo else None
    except (ValueError, OverflowError):
        return None


def load(path):
    rows, bad, seen = [], [], set()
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
            name = r.get("id")
            if not isinstance(name, str) or not name.strip():
                bad.append(f"line {n}: no id")
                continue
            if name in seen:
                bad.append(f"{name} is there twice")
            seen.add(name)
            before = len(bad)
            row = {"id": name, "failed": r.get("failed"), "unplanned": r.get("unplanned"), "restored": None}
            for k in ("failed", "unplanned"):
                if not isinstance(r.get(k), bool):
                    bad.append(f"{name}: {k} should be true or false")
            for k in ("first_commit", "deployed") + (("restored",) if r.get("restored") is not None else ()):
                row[k] = when(r.get(k))
                if row[k] is None:
                    bad.append(f"{name}: {k} needs a date, a time and a zone, such as 2026-03-02T15:40:00Z")
            if len(bad) == before:
                if row["deployed"] < row["first_commit"]:
                    bad.append(f"{name}: released before its first commit")
                if row["restored"] and not row["failed"]:
                    bad.append(f"{name}: has restored, and failed is false")
                elif row["restored"] and row["restored"] < row["deployed"]:
                    bad.append(f"{name}: working again before it was released")
            if len(bad) == before:
                rows.append(row)
    if not rows and not bad:
        bad.append("the file is empty")
    return rows, bad


def span(seconds):
    if seconds < 5400:
        return f"{seconds / 60:.0f} minutes"
    return f"{seconds / 3600:.1f} hours" if seconds < 172800 else f"{seconds / 86400:.1f} days"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--from", dest="start", metavar="DATE", help="first day of the period, such as 2026-03-01")
    p.add_argument("--to", dest="end", metavar="DATE", help="last day of the period, so a quiet end counts too")
    a = p.parse_args()
    try:
        rows, bad = load(a.file)
    except (OSError, UnicodeDecodeError) as e:
        print(f"Can't read {a.file}: {e}", file=sys.stderr)
        return 1
    if bad:
        print("Fix these first:\n" + "\n".join(f"  {b}" for b in bad[:30]))
        return 1
    try:
        start, end = (datetime.date.fromisoformat(x) if x else None for x in (a.start, a.end))
    except ValueError:
        p.error("--from and --to should look like 2026-03-01")
    rows = sorted((r for r in rows if (not start or r["deployed"].date() >= start) and (not end or r["deployed"].date() <= end)), key=lambda r: r["deployed"])
    if start and end and end < start:
        p.error("--to is before --from")
    if not rows:
        print("Nothing was released in this period.")
        return 0
    n = len(rows)
    first, last = start or rows[0]["deployed"].date(), end or rows[-1]["deployed"].date()
    days = (last - first).days + 1
    lead = [(r["deployed"] - r["first_commit"]).total_seconds() for r in rows]
    failed = [r for r in rows if r["failed"]]
    back = [(r["restored"] - r["deployed"]).total_seconds() for r in failed if r["restored"]]
    unplanned = sum(r["unplanned"] for r in rows)
    print(f"{n} releases, {first} to {last} ({days} days).\n")
    print("| Measure | Result |\n|---|---|")
    print(f"| Change lead time | {span(statistics.median(lead))} (longest {span(max(lead))}) |")
    print(f"| Deployment frequency | {n / days * 7:.1f} a week |" if days >= 7 else f"| Deployment frequency | {n} in {days} days |")
    print(f"| Failed deployment recovery time | {span(statistics.median(back)) if back else 'no failed release has recovered' if failed else 'nothing failed'} |")
    print(f"| Change fail rate | {len(failed)} of {n} ({len(failed) / n:.0%}) |")
    print(f"| Deployment rework rate | {unplanned} of {n} ({unplanned / n:.0%}) |")
    notes = []
    waiting = [r["id"] for r in failed if not r["restored"]]
    if waiting:
        notes.append(f"Failed, with no recovery time: {', '.join(waiting[:8])}. Still broken, or not written down?")
    gap, at = max(((b["deployed"] - x["deployed"]).total_seconds(), x["id"]) for x, b in zip(rows, rows[1:])) if n > 1 else (0, "")
    if not (start and end):
        notes.append("The period runs from the first release to the last, which makes them look more frequent. Add --from and --to for the real one.")
    quiet = (last - rows[-1]["deployed"].date()).days
    if quiet > 14:
        notes.append(f"Nothing was released in the last {quiet} days of the period.")
    if gap > 14 * 86400:
        notes.append(f"Nothing was released for {span(gap)} after {at}. Ask what was waiting.")
    if n < 10:
        notes.append(f"{n} releases is few, so one bad week moves these a lot.")
    if notes:
        print("\n" + "\n".join(f"- {x}" for x in notes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
