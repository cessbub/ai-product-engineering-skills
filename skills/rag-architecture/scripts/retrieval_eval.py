#!/usr/bin/env python3
"""Test the search half of a RAG system. Standard library only.

  retrieval_eval.py questions.jsonl results.jsonl --k 5,10,20
  retrieval_eval.py questions.jsonl results.jsonl --k 10 --split test --min 0.9

Shows how often every needed passage was in the top k. Exits 1 if anyone was
given a passage they may not see, a question has no result, or --min isn't met.
"""
import argparse
import json
import sys
from collections import defaultdict


def read(path):
    rows, seen = [], set()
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
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"]:
            sys.exit(f'{path} line {n}: needs an "id" in text')
        if row["id"] in seen:
            sys.exit(f"{path} line {n}: id {row['id']} used twice")
        seen.add(row["id"])
        rows.append(row)
    if not rows:
        sys.exit(f"{path} is empty")
    return rows


def names(v):
    return isinstance(v, list) and all(isinstance(x, str) and x for x in v)


def needs_of(q, path):
    """Each need as a list of passages, any one of which will do."""
    v = q.get("needs")
    if not isinstance(v, list):
        sys.exit(f"{path}: {q['id']} needs a \"needs\" list. Use [] when the documents don't cover it.")
    out = [[x] if isinstance(x, str) else x for x in v]
    if not all(names(x) and x for x in out):
        sys.exit(f"{path}: {q['id']} has something in needs that isn't a passage id")
    return out


def rank(options, passages):
    found = [passages.index(p) + 1 for p in options if p in passages]
    return min(found) if found else None


def main():
    p = argparse.ArgumentParser(description="Test the search half of a RAG system.")
    p.add_argument("questions")
    p.add_argument("results")
    p.add_argument("--k", default="5,10,20", help="cut-offs to compare, such as 5,10,20")
    p.add_argument("--split", help="only this split, such as dev or test")
    p.add_argument("--index", help="text file with every passage id in the index, to catch renamed ones")
    p.add_argument("--access", help='JSON lines with who may see each passage: {"id": "pay#1", "groups": ["finance"]}. Then each question needs "as", the groups of the person asking')
    p.add_argument("--min", type=float, help="lowest share allowed at the largest k, from 0 to 1")
    a = p.parse_args()
    try:
        ks = sorted({int(x) for x in a.k.split(",")})
    except ValueError:
        sys.exit("--k should look like 5,10,20")
    if ks[0] < 1:
        sys.exit("--k values should be 1 or more")
    if a.min is not None and not 0 <= a.min <= 1:
        sys.exit("--min goes from 0 to 1")

    questions = [q for q in read(a.questions) if not a.split or q.get("split") == a.split]
    if not questions:
        sys.exit(f"No questions with split {a.split}")
    results = {}
    for r in read(a.results):
        if not names(r.get("passages")):
            sys.exit(f"{a.results}: {r['id']} needs a \"passages\" list of ids")
        results[r["id"]] = r["passages"]

    if a.index:
        try:
            with open(a.index, encoding="utf-8") as f:
                known = {line.strip() for line in f if line.strip()}
        except (OSError, UnicodeDecodeError) as e:
            sys.exit(f"Can't read {a.index}: {e}")
        used = {x for q in questions for need in needs_of(q, a.questions) for x in need}
        used |= {x for q in questions if names(q.get("forbidden", [])) for x in q.get("forbidden", [])}
        if used - known:
            sys.exit("These passages are in the questions and not in the index:\n  " + "\n  ".join(sorted(used - known)))

    allowed = {}
    if a.access:
        for row in read(a.access):
            if not names(row.get("groups")):
                sys.exit(f'{a.access}: {row["id"]} needs a "groups" list. Leaving it out would hide a leak.')
            allowed[row["id"]] = set(row["groups"])
        for q in questions:
            if not names(q.get("as")):
                sys.exit(f'{a.questions}: {q["id"]} needs "as", the groups of the person asking, because you passed --access')

    leaks, absent, misses = [], [], []
    hits, totals, uncovered = defaultdict(int), defaultdict(int), 0
    for q in questions:
        need, forbidden = needs_of(q, a.questions), q.get("forbidden", [])
        if not names(forbidden):
            sys.exit(f"{a.questions}: {q['id']} forbidden should be a list of passage ids")
        if q["id"] not in results:
            absent.append(q["id"])
            continue
        passages = results[q["id"]]
        # Any rank counts as a leak, because the person's search returned it.
        leaks += [f"{q['id']}: {x} at rank {passages.index(x) + 1}" for x in forbidden if x in passages]
        for n, x in enumerate(passages if a.access else [], 1):
            if x in forbidden:
                continue
            if x not in allowed:
                leaks.append(f"{q['id']}: {x} at rank {n} has no access list, so nobody knows who may see it")
            elif not allowed[x] & set(q["as"]):
                leaks.append(f"{q['id']}: {x} at rank {n} is for {', '.join(sorted(allowed[x])) or 'nobody'}, and this person is in {', '.join(q['as']) or 'no group'}")
        if not need:
            uncovered += 1
            continue
        kind = str(q.get("kind", "all"))
        ranks = [rank(options, passages) for options in need]
        totals[kind] += 1
        for k in ks:
            hits[kind, k] += all(r and r <= k for r in ranks)
        late = [f"{' or '.join(o)} ({'rank ' + str(r) if r else 'not returned'})"
                for o, r in zip(need, ranks) if not r or r > ks[-1]]
        if late:
            misses.append(f"{q['id']} [{kind}]: {'; '.join(late)}")

    total = sum(totals.values())
    if total:
        print("Every needed passage in the top k:\n")
        print("| Kind | " + " | ".join(f"top {k}" for k in ks) + " |")
        print("|---|" + "---|" * len(ks))
        for kind in sorted(totals):
            print(f"| {kind} | " + " | ".join(f"{hits[kind, k]} of {totals[kind]}" for k in ks) + " |")
        if len(totals) > 1:
            print("| Total | " + " | ".join(f"{sum(hits[x, k] for x in totals)} of {total}" for k in ks) + " |")
        if total < 40:
            print(f"\nOnly {total} questions, so one or two answers can move these numbers.")
    if uncovered:
        print(f"\n{uncovered} questions the documents don't cover. Test those on the answers, not the search.")
    longest = max((len(v) for v in results.values()), default=0)
    if longest < ks[-1]:
        print(f"\nThe longest result has {longest} passages, so top {ks[-1]} means everything that was returned.")
    if misses:
        print(f"\nNot in the top {ks[-1]}:\n  " + "\n  ".join(misses))
    failed = False
    if absent:
        print("\nNo result for: " + ", ".join(absent))
        failed = True
    if leaks:
        print("\nFORBIDDEN passages returned:\n  " + "\n  ".join(leaks))
        failed = True
    if not a.access:
        some = any(q.get("forbidden") for q in questions)
        print("\nAccess was checked only for the passages listed as forbidden." if some else "\nACCESS WASN'T CHECKED, so this can't tell you if anyone saw something private.")
        print("If some passages are private, use --access to check every passage that came back.")
    if a.min is not None:
        share = sum(hits[x, ks[-1]] for x in totals) / total if total else 0
        ok = total > 0 and share >= a.min
        print(f"\nTop {ks[-1]}: {share:.0%}, needed {a.min:.0%}: " + ("passed" if ok else "FAILED"))
        failed = failed or not ok
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
