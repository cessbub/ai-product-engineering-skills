#!/usr/bin/env python3
"""Score extracted fields against answers typed by a person. Standard library only.

  score_fields.py truth.jsonl outputs.jsonl
  score_fields.py truth.jsonl outputs.jsonl --match total=money,vendor=text --by supplier

truth.jsonl    {"id": "d1", "supplier": "Oakley", "fields": {"total": 90, "po": null}}
outputs.jsonl  {"id": "d1", "status": "review", "fields": {"total": 90, "po": null}}

A field can also be {"value": 90, "quote": "Total: 90.00"}. "status" is "ok" or
"review", and says whether the document went to a person.

--match is exact (default), money (within 0.005) or text (ignores capitals,
spacing and punctuation). Exits 1 if a wrong value got past review.
"""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict

KINDS = ["right", "correctly empty", "wrong", "made up", "missed"]


def read(path):
    rows = {}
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
            sys.exit(f"{path} line {n}: not valid JSON ({e.msg})")
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not isinstance(row.get("fields"), dict):
            sys.exit(f'{path} line {n}: needs an "id" in text and "fields"')
        if row["id"] in rows:
            sys.exit(f"{path} line {n}: id {row['id']} used twice")
        if row.get("status") not in (None, "ok", "review"):
            sys.exit(f"{path} line {n}: status should be ok or review")
        rows[row["id"]] = row
    if not rows:
        sys.exit(f"{path} is empty")
    return rows


def plain(v):
    v = v.get("value") if isinstance(v, dict) else v
    return None if isinstance(v, str) and not v.strip() else v


def number(v):
    try:
        return float(str(v).replace(",", "")) if not isinstance(v, bool) else None
    except ValueError:
        return None


def same(want, got, how):
    if how == "money":
        a, b = number(want), number(got)
        return a is not None and b is not None and abs(a - b) < 0.005
    if how == "text":
        tidy = lambda v: re.sub(r"[\W_]+", "", str(v)).lower()
        return tidy(want) == tidy(got)
    if isinstance(want, str) or isinstance(got, str):
        return str(want).strip() == str(got).strip()
    return want == got


def grade(want, got, how):
    if want is None:
        return "correctly empty" if got is None else "made up"
    if got is None:
        return "missed"
    return "right" if same(want, got, how) else "wrong"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("truth")
    p.add_argument("outputs")
    p.add_argument("--match", default="", help="such as total=money,vendor=text")
    p.add_argument("--by", metavar="FIELD", help="also show documents per group, such as supplier")
    a = p.parse_args()
    how = {}
    for part in filter(None, a.match.split(",")):
        name, _, kind = part.partition("=")
        if kind not in ("exact", "money", "text"):
            sys.exit("--match should look like total=money,vendor=text")
        how[name] = kind

    truth, outputs = read(a.truth), read(a.outputs)
    names = list(dict.fromkeys(f for t in truth.values() for f in t["fields"]))
    unknown = sorted(set(how) - set(names))
    if unknown:
        sys.exit(f"--match names fields that aren't in the answers: {', '.join(unknown)}")

    counts, slipped, slipped_docs, wrong_docs = defaultdict(Counter), [], set(), set()
    done = [d for d in truth if d in outputs]
    absent = [d for d in truth if d not in outputs]
    for doc in done:
        out = outputs[doc]
        for field, answer in truth[doc]["fields"].items():
            want, got = plain(answer), plain(out["fields"].get(field))
            result = grade(want, got, how.get(field, "exact"))
            counts[field][result] += 1
            if result in ("wrong", "made up", "missed"):
                wrong_docs.add(doc)
                if out.get("status") != "review":
                    slipped_docs.add(doc)
                    slipped.append(f"{doc} {field}: {result}, wanted {want!r}, got {got!r}")

    print("| Field | " + " | ".join(KINDS) + " |\n|---|" + "---|" * len(KINDS))
    for f in names:
        print(f"| {f} | " + " | ".join(str(counts[f][k]) for k in KINDS) + " |")

    if any(outputs[d].get("status") for d in done):
        sent = [d for d in done if outputs[d].get("status") == "review"]
        needed = sum(d in wrong_docs for d in sent)
        print(f"\nSent to a person: {len(sent)} of {len(done)} documents. {needed} of those had something to fix.")
    else:
        print("\nNo status given, so every mistake counts as unseen.")
    print(f"Mistakes nobody would see: {len(slipped)}")
    if slipped:
        print("  " + "\n  ".join(slipped))

    if a.by:
        groups = defaultdict(list)
        for d in done:
            groups[str(truth[d].get(a.by, "(missing)"))].append(d)
        print(f"\n| {a.by} | Documents | All right | With unseen mistakes | True rate could still be |\n|---|---|---|---|---|")
        for g, docs in sorted(groups.items(), key=lambda x: -len(x[1])):
            unseen = sum(d in slipped_docs for d in docs)
            # With none seen in n documents, up to about 3 in n could still be wrong (95% confidence).
            top = "" if unseen else f"up to {min(100, 300 / len(docs)):.0f}%"
            print(f"| {g} | {len(docs)} | {sum(d not in wrong_docs for d in docs)} | {unseen} | {top} |")
        print("Before you let a group skip review, look at the last column as well as the zeros.")
    if absent:
        print("\nNo output for: " + ", ".join(absent))
    if len(done) < 20:
        print(f"\nOnly {len(done)} documents, so treat these as a first look.")
    sys.exit(1 if slipped or absent else 0)


if __name__ == "__main__":
    main()
