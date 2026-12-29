#!/usr/bin/env python3
"""Count labelled LLM outputs. Standard library only.

  tally.py labels.jsonl                         failure rate and failure types
  tally.py labels.jsonl --by vendor             failure rate per group
  tally.py after.jsonl --before labels.jsonl    what was fixed, what newly broke
  tally.py labels.jsonl --judge                 how well an LLM judge matches the labels
"""
import argparse
import json
import math
import sys
from collections import Counter, defaultdict

SAMPLES = {"random", "targeted"}
VERDICTS = {"pass", "fail", "unsure"}
CAUSES = {"input", "retrieval", "instructions", "model", "after", "tool"}
SEVERITIES = {"high": 0, "medium": 1, "low": 2}


def load(path):
    rows, problems, seen = [], [], set()
    try:
        with open(path, encoding="utf-8") as f:
            lines = f.read().split("\n")
    except (OSError, UnicodeDecodeError) as e:
        sys.exit(f"Can't read {path}: {e}")
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as e:
            problems.append(f"line {n}: not valid JSON ({e.msg})")
            continue
        if not isinstance(row, dict):
            problems.append(f"line {n}: expected a JSON object")
            continue
        wrong = [k for k in ("id", "sample", "verdict", "note", "type", "cause", "severity", "judge")
                 if row.get(k) is not None and not isinstance(row[k], str)]
        if wrong:
            problems.append(f"line {n}: {', '.join(wrong)} should be text")
            continue
        rid = str(row.get("id") or "").strip()
        where = f"line {n} ({rid or 'no id'})"
        if not rid:
            problems.append(f"{where}: missing id")
        elif rid in seen:
            problems.append(f"{where}: id used twice")
        seen.add(rid)
        row["id"] = rid
        if row.get("extra") not in (None, True, False):
            problems.append(f"{where}: extra should be true or false")
        elif row.get("extra") and row.get("verdict") != "fail":
            problems.append(f"{where}: extra is only for a second failure in the same case")
        if row.get("sample") not in SAMPLES:
            problems.append(f"{where}: sample must be random or targeted")
        if row.get("verdict") not in VERDICTS:
            problems.append(f"{where}: verdict must be pass, fail or unsure")
        if row.get("verdict") == "fail":
            if not row.get("note"):
                problems.append(f"{where}: a failure needs a note")
            if not row.get("type"):
                problems.append(f"{where}: a failure needs a type")
            if row.get("cause") not in CAUSES:
                problems.append(f"{where}: cause must be one of {', '.join(sorted(CAUSES))}")
            if row.get("severity") not in SEVERITIES:
                problems.append(f"{where}: severity must be high, medium or low")
        rows.append(row)
    if not rows and not problems:
        problems.append("the file has no rows")
    if problems:
        sys.exit(f"Fix these in {path} first:\n  " + "\n  ".join(problems))
    return rows


def likely_range(k, n, z=1.96):
    """95% Wilson interval, which stays sensible for small samples."""
    p = k / n
    mid = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, mid - half), min(1.0, mid + half)


def rate(k, n):
    if n == 0:
        return "no judged cases"
    lo, hi = likely_range(k, n)
    return f"{k} of {n} ({k / n:.0%}, likely range {lo:.0%} to {hi:.0%})"


def judged(rows):
    return [r for r in rows if r["verdict"] != "unsure"]


def fails(rows):
    return [r for r in rows if r["verdict"] == "fail"]


def cases(rows):
    """One row per case. Extra failures in the same case don't count again."""
    return [r for r in rows if not r.get("extra")]


def summary(all_rows):
    rows = cases(all_rows)
    rand = [r for r in rows if r["sample"] == "random"]
    targ = [r for r in rows if r["sample"] == "targeted"]
    unsure = [r["id"] for r in rows if r["verdict"] == "unsure"]
    print(f"Cases: {len(rows)} ({len(rand)} random, {len(targ)} targeted)")
    if rand:
        print(f"Failure rate, random cases only: {rate(len(fails(rand)), len(judged(rand)))}")
    else:
        print("Failure rate: unknown, because there are no random cases")
    if targ:
        print(f"Targeted cases that failed: {len(fails(targ))} of {len(judged(targ))} (not a failure rate)")
    if unsure:
        print(f"Unsure, left out of the rates: {len(unsure)} ({', '.join(unsure)})")

    groups = defaultdict(list)
    for r in fails(all_rows):
        groups[r["type"]].append(r)
    if not groups:
        return

    def order(item):
        rs = item[1]
        n_random = sum(r["sample"] == "random" for r in rs)
        return (-n_random, -len(rs), min(SEVERITIES[r["severity"]] for r in rs), item[0])

    print("\n| Type | Random | Targeted | Worst severity | Cause | Cases |")
    print("|---|---|---|---|---|---|")
    for name, rs in sorted(groups.items(), key=order):
        n_random = sum(r["sample"] == "random" for r in rs)
        worst = min((r["severity"] for r in rs), key=SEVERITIES.get)
        causes = ", ".join(f"{c} ({k})" for c, k in Counter(r["cause"] for r in rs).most_common())
        ids = ", ".join(r["id"] for r in rs)
        print(f"| {name} | {n_random} | {len(rs) - n_random} | {worst} | {causes} | {ids} |")
    print("\nSorted by count, not by priority. Weigh severity and cost of the fix yourself.")


def by_field(rows, field):
    rand = [r for r in rows if r["sample"] == "random"]
    if not rand:
        sys.exit("No random cases, so there are no rates to compare.")
    if not any(field in r for r in rand):
        sys.exit(f'No random case has a "{field}" field.')
    groups = defaultdict(list)
    for r in rand:
        groups[str(r.get(field, "(missing)"))].append(r)
    print(f"\nFailure rate by {field}, random cases only:")
    for name, rs in sorted(groups.items()):
        print(f"  {name}: {rate(len(fails(rs)), len(judged(rs)))}")
    print("Overlapping ranges mean the groups may not really differ.")


def compare(before, after):
    old, new = {r["id"]: r for r in before}, {r["id"]: r for r in after}
    shared = [i for i in old if i in new]
    if not shared:
        sys.exit("The two files share no ids, so there is nothing to compare.")
    moves = defaultdict(list)
    for i in shared:
        moves[(old[i]["verdict"], new[i]["verdict"])].append(i)
    unsure = [i for (a, b), ids in moves.items() if "unsure" in (a, b) for i in ids]
    changed = [
        i for i in moves[("fail", "fail")] if old[i]["type"] != new[i]["type"]
    ]

    def show(label, ids):
        print(f"{label}: {len(ids)}" + (f" ({', '.join(ids)})" if ids else ""))

    print(f"\nBefore and after, {len(shared)} shared cases:")
    show("Fixed", moves[("fail", "pass")])
    show("Newly broken", moves[("pass", "fail")])
    show("Still failing", moves[("fail", "fail")])
    show("Failing in a new way", changed)
    show("Still passing", moves[("pass", "pass")])
    show("Unsure before or after", unsure)
    show("Only in the before file", [i for i in old if i not in new])
    show("Only in the after file", [i for i in new if i not in old])


def judge(rows):
    use = [r for r in judged(rows) if r.get("judge") in ("pass", "fail")]
    skipped = len(rows) - len(use)
    if not use:
        sys.exit('No rows have both a pass/fail verdict and a "judge" of pass or fail.')
    bad = [r for r in use if r["verdict"] == "fail"]
    good = [r for r in use if r["verdict"] == "pass"]
    caught = [r for r in bad if r["judge"] == "fail"]
    left = [r for r in good if r["judge"] == "pass"]
    print(f"\nJudge against labels, {len(use)} cases ({skipped} skipped):")
    print(f"Real failures the judge caught: {rate(len(caught), len(bad))}")
    print(f"Good outputs the judge passed: {rate(len(left), len(good))}")
    missed = [r["id"] for r in bad if r["judge"] == "pass"]
    alarms = [r["id"] for r in good if r["judge"] == "fail"]
    print(f"Missed failures to read: {', '.join(missed) or 'none'}")
    print(f"False alarms to read: {', '.join(alarms) or 'none'}")


def main():
    p = argparse.ArgumentParser(description="Count labelled LLM outputs.")
    p.add_argument("labels")
    p.add_argument("--by", metavar="FIELD", help="failure rate per value of a field")
    p.add_argument("--before", metavar="FILE", help="earlier labels to compare against")
    p.add_argument("--judge", action="store_true", help='score the "judge" field against the labels')
    a = p.parse_args()
    rows = load(a.labels)
    summary(rows)
    if a.by:
        by_field(cases(rows), a.by)
    if a.before:
        compare(cases(load(a.before)), cases(rows))
    if a.judge:
        judge(cases(rows))


if __name__ == "__main__":
    main()
