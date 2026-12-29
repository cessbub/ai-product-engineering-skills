#!/usr/bin/env python3
"""Confusion matrix, precision, recall and F1 for each label, next to simple baselines. Standard library only.

  classify_report.py results.jsonl
  classify_report.py results.jsonl --baseline rule.jsonl
  classify_report.py results.jsonl --positive urgent
  classify_report.py results.jsonl --need urgent:recall=0.95

Exits 1 if the file has a problem, a --need isn't met, or it rests on too few cases.
"""
import argparse
import collections
import json
import math
import sys

NONE = "(no answer)"
ENOUGH = 30


def filled(v):
    return isinstance(v, str) and bool(v.strip())


def load(path):
    rows, bad = {}, []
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
            bad += [f"line {n}: {k} is missing" for k in ("id", "truth") if not filled(r.get(k))]
            if "predicted" not in r or not (r["predicted"] is None or filled(r["predicted"])):
                bad.append(f"line {n}: predicted should be a label, or null for no answer")
            score = r.get("score")
            if score is not None and (not isinstance(score, (int, float)) or isinstance(score, bool) or not 0 <= score <= 1):
                bad.append(f"line {n}: score should be from 0 to 1")
            if len(bad) > before:
                continue
            if r["id"] in rows:
                bad.append(f"line {n}: {r['id']} is there twice")
            rows[r["id"]] = {"truth": r["truth"].strip(), "said": r["predicted"].strip() if r["predicted"] else NONE, "score": score}
    if not rows and not bad:
        bad.append("the file is empty")
    return rows, [f"{path}, {b}" for b in bad]


def likely(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f"{max(0, mid - half):.0%} to {min(1, mid + half):.0%}"


def scores(rows, label):
    hit = sum(r["truth"] == label == r["said"] for r in rows)
    said, real = sum(r["said"] == label for r in rows), sum(r["truth"] == label for r in rows)
    precision, recall = hit / said if said else None, hit / real if real else None
    both = (precision or 0) + (recall or 0)
    f1 = None if real == 0 else 0.0 if not both else 2 * (precision or 0) * recall / both
    return {"hit": hit, "said": said, "real": real, "precision": precision, "recall": recall, "f1": f1}


def percent(v):
    return "-" if v is None else f"{v:.0%}"


def right(rows):
    return sum(r["truth"] == r["said"] for r in rows)


def luck(better, worse):
    n = better + worse
    return 1.0 if not n else min(1.0, 2 * sum(math.comb(n, k) for k in range(max(better, worse), n + 1)) / 2 ** n)


def parse_need(text, labels):
    label, _, rest = text.rpartition(":")
    measure, _, value = rest.partition("=")
    try:
        value = float(value)
    except ValueError:
        value = -1
    if label not in labels or measure not in ("precision", "recall", "f1") or not 0 <= value <= 1:
        return None
    return label, measure, value


def cutoffs(rows, label):
    print(f"\nCut-offs for {label}:\n\n| Say {label} from | Found | Missed | False alarms | Precision | Recall |\n|---|---|---|---|---|---|")
    for step in range(1, 10):
        cut = step / 10
        found = sum(r["score"] >= cut and r["truth"] == label for r in rows)
        alarms = sum(r["score"] >= cut and r["truth"] != label for r in rows)
        real = sum(r["truth"] == label for r in rows)
        print(f"| {cut:.1f} | {found} | {real - found} | {alarms} | {percent(found / (found + alarms) if found + alarms else None)} | {percent(found / real)} |")
    print("\nChoose one on cases you may look at, then confirm it on the test set.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("results")
    p.add_argument("--baseline", help="results of a simpler way on the same cases")
    p.add_argument("--positive", help="show cut-offs for this label, using each line's score")
    p.add_argument("--need", action="append", default=[], help="label:measure=value, such as urgent:recall=0.95")
    p.add_argument("--allow-few", action="store_true", help=f"let --need pass with fewer than {ENOUGH} cases of a label")
    a = p.parse_args()
    try:
        cases, bad = load(a.results)
        base, more = load(a.baseline) if a.baseline else ({}, [])
    except (OSError, UnicodeDecodeError) as e:
        print(f"Can't read the file: {e}", file=sys.stderr)
        return 1
    bad += more
    rows = list(cases.values())
    count = collections.Counter(r["truth"] for r in rows)
    labels = [k for k, _ in sorted(count.items(), key=lambda x: (-x[1], x[0]))]
    needs = [(t, parse_need(t, labels)) for t in a.need]
    bad += [f"--need {t}: should look like urgent:recall=0.95, with a label from the file" for t, n in needs if n is None]
    if a.baseline and not bad:
        if base.keys() != cases.keys():
            bad.append("the baseline needs the same ids as the results")
        elif any(base[i]["truth"] != cases[i]["truth"] for i in cases):
            bad.append("the baseline has a different truth for some ids")
    if a.positive and not bad:
        if a.positive not in labels:
            bad.append(f"--positive {a.positive}: no case has that label")
        elif any(r["score"] is None for r in rows):
            bad.append("--positive needs a score on every line")
    if bad:
        print("Fix these first:\n" + "\n".join(f"  {b}" for b in bad[:30]))
        return 1
    n, k = len(rows), right(rows)
    columns = labels + sorted({r["said"] for r in rows} - set(labels) - {NONE}) + ([NONE] if any(r["said"] == NONE for r in rows) else [])
    pairs = collections.Counter((r["truth"], r["said"]) for r in rows)
    print("Rows are the truth. Columns are what it said.\n")
    print("| | " + " | ".join(columns) + " |\n|---|" + "---|" * len(columns))
    for t in labels:
        print(f"| **{t}** | " + " | ".join(str(pairs[t, s]) for s in columns) + " |")
    table = {x: scores(rows, x) for x in labels}
    print("\n| Label | Cases | Precision | Recall | Likely range of recall | F1 |\n|---|---|---|---|---|---|")
    for x, s in table.items():
        print(f"| {x} | {s['real']} | {percent(s['precision'])} | {percent(s['recall'])} | {likely(s['hit'], s['real'])} | {percent(s['f1'])} |")
    print(f"\nAverage F1 over labels: {sum(s['f1'] for s in table.values()) / len(table):.0%}")
    print(f"Right overall: {k} of {n} ({k / n:.0%}). Always saying \"{labels[0]}\" gets {count[labels[0]]} of {n} ({count[labels[0]] / n:.0%}).")
    notes = []
    if k <= count[labels[0]]:
        notes.append("It's no better overall than giving the same answer every time. Check the rare labels before you decide it's useless.")
    wrong = [(c, t, s) for (t, s), c in pairs.items() if t != s]
    if wrong:
        c, t, s = max(wrong, key=lambda x: (x[0], x[1], x[2]))
        notes.append(f"Most common mistake: {t} taken for {s}, {c} times.")
    odd = [x for x in columns if x not in labels and x != NONE]
    if odd:
        notes.append(f"It used labels that no case has: {', '.join(odd)}.")
    few = [x for x in labels if count[x] < ENOUGH]
    if few:
        notes.append(f"Fewer than {ENOUGH} cases for {', '.join(few)}, so those scores are rough.")
    if a.baseline:
        better = sum(cases[i]["said"] == cases[i]["truth"] != base[i]["said"] for i in cases)
        worse = sum(base[i]["said"] == base[i]["truth"] != cases[i]["said"] for i in cases)
        chance = luck(better, worse)
        print(f"\nThe baseline got {right(base.values())} of {n}. This one fixed {better} and broke {worse}.")
        print("| Label | Recall before | Recall now | Precision before | Precision now |\n|---|---|---|---|---|")
        for x in labels:
            old = scores(list(base.values()), x)
            print(f"| {x} | {percent(old['recall'])} | {percent(table[x]['recall'])} | {percent(old['precision'])} | {percent(table[x]['precision'])} |")
        if better <= worse:
            notes.append("It doesn't beat the baseline overall.")
        elif chance > 0.05:
            notes.append(f"It beats the baseline, but this could be luck ({chance:.0%} of the time). Add cases.")
        else:
            notes.append(f"It beats the baseline, and that's unlikely to be luck ({chance:.1%}).")
    if a.positive:
        cutoffs(rows, a.positive)
    failed = False
    for text, (label, measure, value) in needs:
        got = table[label][measure] or 0
        failed |= got < value
        notes.append(f"{'NOT MET' if got < value else 'Met'}: {label} {measure} is {got:.0%}, and needs {value:.0%}.")
        # Recall rests on the real cases, precision on how often it said the label, and F1 on both.
        real, said = count[label], table[label]["said"]
        rests, what = {"recall": (real, "real"), "precision": (said, "predicted"), "f1": min((real, "real"), (said, "predicted"))}[measure]
        if got >= value and rests < ENOUGH and not a.allow_few:
            failed = True
            notes.append(f"NOT ENOUGH: that rests on {rests} {what} {'case' if rests == 1 else 'cases'} of {label}, so it could be luck. Get to {ENOUGH}, or add --allow-few if you accept that.")
    print("\n" + "\n".join(f"- {x}" for x in notes) if notes else "")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
