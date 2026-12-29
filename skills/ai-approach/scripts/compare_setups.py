#!/usr/bin/env python3
"""Compare setups on the same cases by quality, cost and speed. Standard library only.

  compare_setups.py runs.jsonl
  compare_setups.py runs.jsonl --min-right 0.9 --max-p95 8
  compare_setups.py runs.jsonl --cascade small,large

Exits 1 if the file can't be compared fairly, or no setup meets the limits.
"""
import argparse
import json
import math
import sys


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v < 1e15


def filled(v):
    return isinstance(v, str) and bool(v.strip())


def load(path):
    rows, bad = [], []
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
            before = len(bad)
            bad += [f"line {n}: {k} is missing" for k in ("id", "setup") if not filled(r.get(k))]
            bad += [f"line {n}: {k} should be a number, 0 or more" for k in ("cost", "seconds") if not is_number(r.get(k))]
            if not isinstance(r.get("right"), bool):
                bad.append(f"line {n}: right should be true or false")
            if "sure" in r and not isinstance(r["sure"], bool):
                bad.append(f"line {n}: sure should be true or false")
            if len(bad) == before:
                rows.append(r)
    setups = {}
    for r in rows:
        cases = setups.setdefault(r["setup"], {})
        if r["id"] in cases:
            bad.append(f"{r['setup']}: {r['id']} is there twice")
        cases[r["id"]] = r
    if not rows and not bad:
        bad.append("the file is empty")
    if not bad:
        everything = set().union(*setups.values())
        for name, cases in setups.items():
            gone = sorted(everything - cases.keys())
            if gone:
                bad.append(f"{name}: no result for {', '.join(gone[:5])}{' and more' if len(gone) > 5 else ''}. Every setup needs the same cases.")
    return setups, bad


def likely(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, mid - half), min(1, mid + half)


def luck(a, b):
    """How often a gap this size between two equal setups would turn up by chance (exact sign test)."""
    better = sum(b[i]["right"] and not a[i]["right"] for i in a)
    worse = sum(a[i]["right"] and not b[i]["right"] for i in a)
    n = better + worse
    return 1.0 if not n else min(1.0, 2 * sum(math.comb(n, k) for k in range(max(better, worse), n + 1)) / 2 ** n)


def within(values, share):
    return sorted(values)[max(0, math.ceil(share * len(values)) - 1)]


def measure(name, cases):
    rows = list(cases.values())
    k, n = sum(r["right"] for r in rows), len(rows)
    return {"name": name, "cases": cases, "k": k, "n": n, "share": k / n, "range": likely(k, n),
            "cost": sum(r["cost"] for r in rows) / n * 1000, "p50": within([r["seconds"] for r in rows], 0.5),
            "p95": within([r["seconds"] for r in rows], 0.95)}


def cascade(first, second):
    out = {}
    for i, a in first.items():
        b = second[i]
        out[i] = a if a["sure"] else {"id": i, "right": b["right"], "cost": a["cost"] + b["cost"], "seconds": a["seconds"] + b["seconds"]}
    return out


def money(v):
    return f"{v:,.2f}" if v >= 0.1 or v == 0 else f"{v:.2g}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("runs")
    p.add_argument("--min-right", type=float, help="lowest share right that's acceptable, from 0 to 1")
    p.add_argument("--max-p95", type=float, help="longest wait allowed for 95%% of cases, in seconds")
    p.add_argument("--cascade", help="two setups, such as small,large")
    a = p.parse_args()
    if a.min_right is not None and not 0 <= a.min_right <= 1:
        p.error("--min-right goes from 0 to 1")
    try:
        setups, bad = load(a.runs)
    except (OSError, UnicodeDecodeError) as e:
        print(f"Can't read {a.runs}: {e}", file=sys.stderr)
        return 1
    notes = []
    if a.cascade and not bad:
        names = a.cascade.split(",")
        if len(names) != 2 or names[0] == names[1] or not all(n in setups for n in names):
            bad.append(f"--cascade needs two different setups from: {', '.join(setups)}")
        elif not all("sure" in r for r in setups[names[0]].values()):
            bad.append(f'{names[0]}: every line needs "sure" to work out a cascade')
        else:
            first = setups[names[0]]
            up = sum(not r["sure"] for r in first.values())
            missed = sorted(i for i, r in first.items() if r["sure"] and not r["right"])
            setups[f"{names[0]}, then {names[1]}"] = cascade(first, setups[names[1]])
            notes.append(f"{up} of {len(first)} cases go on to {names[1]}.")
            notes.append(f"{names[0]} was sure and wrong {len(missed)} times{': ' + ', '.join(missed[:8]) if missed else ''}. Nothing catches those.")
            if up > len(first) / 2:
                notes.append(f"More than half go on, so {names[1]} alone may be simpler and faster.")
    if bad:
        print("Fix these first:\n" + "\n".join(f"  {b}" for b in bad[:30]))
        return 1
    done = [measure(n, c) for n, c in setups.items()]
    print(f"{done[0]['n']} cases, the same for every setup.\n")
    print("| Setup | Right | Likely range | Cost of 1,000 | Half within | 95% within |\n|---|---|---|---|---|---|")
    for m in sorted(done, key=lambda m: (m["cost"], m["name"])):
        print(f"| {m['name']} | {m['k']} of {m['n']} | {m['range'][0]:.0%} to {m['range'][1]:.0%} | {money(m['cost'])} | {m['p50']:.1f}s | {m['p95']:.1f}s |")
    for m in done:
        beaten = [o["name"] for o in done if o is not m and o["share"] >= m["share"] and o["cost"] <= m["cost"] and o["p95"] <= m["p95"]
                  and (o["share"], -o["cost"], -o["p95"]) != (m["share"], -m["cost"], -m["p95"])]
        if beaten:
            notes.append(f"{m['name']} is no better than {beaten[0]} on anything, so drop it.")
    best = max(done, key=lambda m: (m["share"], -m["cost"]))
    for m in done:
        if m is not best and m["share"] < best["share"]:
            chance = luck(m["cases"], best["cases"])
            if chance > 0.05:
                notes.append(f"{best['name']} did better than {m['name']}, but a gap like this could be luck ({chance:.0%} of the time). Add cases before you pay for it.")
    code = 0
    if a.min_right is not None or a.max_p95 is not None:
        passed = [m for m in done if (a.min_right is None or m["share"] >= a.min_right) and (a.max_p95 is None or m["p95"] <= a.max_p95)]
        if passed:
            pick = min(passed, key=lambda m: (m["cost"], -m["share"]))
            notes.append(f"Cheapest that meets your limits: {pick['name']}.")
            if a.min_right is not None and pick["range"][0] < a.min_right:
                notes.append(f"Its real score could be as low as {pick['range'][0]:.0%}, so test more cases before you rely on it.")
        else:
            code = 1
            notes.append("Nothing meets your limits. Improve the prompt, split the task, or change the limit knowingly.")
    if done[0]["n"] < 30:
        notes.append(f"{done[0]['n']} cases is few. Treat this as a first look.")
    print("\n" + "\n".join(f"- {n}" for n in notes) if notes else "")
    return code


if __name__ == "__main__":
    sys.exit(main())
