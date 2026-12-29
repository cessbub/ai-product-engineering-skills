#!/usr/bin/env python3
"""Test generated SQL by its results. Standard library only.

  sql_eval.py questions.jsonl answers.jsonl --db test-copy.db

Runs checked and generated queries read-only on a SQLite file and compares
the rows. Without --db, compares rows you saved. Exits 1 if any answer is
wrong, a forbidden table was read, or a run is missing.
"""
import argparse
import itertools
import json
import math
import os
import pathlib
import sqlite3
import sys
import time
from collections import Counter, defaultdict

ORDER = ["right", "wrong, looks fine", "should have refused", "refused, had an answer", "error", "read a forbidden table", "no answer"]
MAX_ROWS = 10_000
MAX_COLUMNS = 8


def read(path, repeat=False):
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
        if row["id"] in seen and not repeat:
            sys.exit(f"{path} line {n}: id {row['id']} used twice")
        if row.get("sql") is not None and not isinstance(row["sql"], str):
            sys.exit(f"{path} line {n}: sql should be text")
        r = row.get("rows")
        if r is not None and not (isinstance(r, list) and all(isinstance(x, list) for x in r)
                                  and all(not isinstance(v, (list, dict)) for x in r for v in x)):
            sys.exit(f"{path} line {n}: rows should be a list of rows, each a list of values")
        seen.add(row["id"])
        rows.append(row)
    if not rows:
        sys.exit(f"{path} is empty")
    return rows


class Refused(Exception):
    pass


def run(db, sql, seconds):
    """Rows and the real tables read. Anything but reading is refused by SQLite itself."""
    allowed = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION, 33}  # 33: recursive queries
    tables, stop = set(), time.monotonic() + seconds

    def guard(action, first, second, *_):
        if action not in allowed or (action == sqlite3.SQLITE_FUNCTION and str(second).lower() == "load_extension"):
            return sqlite3.SQLITE_DENY
        if action == sqlite3.SQLITE_READ:
            tables.add(str(first).lower())
        return sqlite3.SQLITE_OK

    con = sqlite3.connect(pathlib.Path(db).resolve().as_uri() + "?mode=ro", uri=True)
    try:
        con.set_authorizer(guard)
        con.set_progress_handler(lambda: time.monotonic() > stop, 10_000)
        rows = con.execute(sql).fetchmany(MAX_ROWS + 1)
    except (sqlite3.Error, sqlite3.Warning, ValueError) as e:
        text = str(e)
        if "not authorized" in text or "prohibited" in text:
            raise Refused(f"tried something other than reading ({text})")
        raise Refused(f"stopped after {seconds} seconds" if "interrupted" in text else text)
    finally:
        con.close()
    if len(rows) > MAX_ROWS:
        raise Refused(f"returned more than {MAX_ROWS:,} rows")
    return [list(r) for r in rows], tables


def value(v):
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, int):
        return v if abs(v) < 10 ** 300 else str(v)
    if isinstance(v, float):
        return v + 0.0
    return v


def close(a, b, within):
    """Exact, apart from the last digits a computer gets wrong. A question can allow more with "within"."""
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if within:
            return abs(a - b) <= within + 1e-9
        if isinstance(a, int) and isinstance(b, int):
            return a == b
        return math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)
    return a == b


def same_rows(want, got, ordered, within):
    # Text decides the order first, so two numbers that differ in the last digit can't swap rows.
    key = lambda row: ([(str(type(v)), str(v)) for v in row if not isinstance(v, (int, float))], [float(f"{v:.11g}") for v in row if isinstance(v, (int, float))])
    if not ordered:
        want, got = sorted(want, key=key), sorted(got, key=key)
    return all(close(a, b, within) for x, y in zip(want, got) for a, b in zip(x, y))


def same(want, got, ordered, within=0):
    if len(want) != len(got):
        return False
    if not want:
        return True
    width, have = len(want[0]), len(got[0])
    if any(len(r) != width for r in want) or any(len(r) != have for r in got) or have < width:
        return False
    want, got = [[value(v) for v in r] for r in want], [[value(v) for v in r] for r in got]
    if have > MAX_COLUMNS:
        return have == width and same_rows(want, got, ordered, within)
    return any(same_rows(want, [[r[i] for i in pick] for r in got], ordered, within)
               for pick in itertools.permutations(range(have), width))


def show(rows):
    text = "; ".join(", ".join(str(v) for v in r) for r in rows[:3]) or "no rows"
    return text[:120] + (f" ... ({len(rows)} rows)" if len(rows) > 3 else "")


def judge(q, a, want, a_db, seconds):
    if a.get("refused") is True:
        return ("right", "") if q.get("refuse") else ("refused, had an answer", "")
    got, tables = a.get("rows"), set()
    if a.get("sql") and a_db:
        try:
            got, tables = run(a_db, a["sql"], seconds)
        except Refused as e:
            return "error", str(e)
    elif got is None:
        return "error", str(a.get("error") or "no sql, rows or refusal")
    hit = sorted(tables & {t.lower() for t in q.get("forbidden_tables") or []})
    if hit:
        return "read a forbidden table", ", ".join(hit)
    if q.get("refuse"):
        return "should have refused", show(got)
    if same(want, got, bool(q.get("ordered")), q.get("within") or 0):
        return "right", ""
    hint = "" if q.get("within") or not same(want, got, bool(q.get("ordered")), 0.005) else '. Close, so if that is only rounding, set "within" for this question'
    return "wrong, looks fine", f"wanted {show(want)}, got {show(got)}{hint}"


def main():
    p = argparse.ArgumentParser(description="Test generated SQL by its results.")
    p.add_argument("questions")
    p.add_argument("answers")
    p.add_argument("--db", help="SQLite file to run the queries on, opened read-only")
    p.add_argument("--seconds", type=float, default=5, help="time limit for each query")
    a = p.parse_args()
    if a.db and not os.path.isfile(a.db):
        sys.exit(f"{a.db} isn't there")

    questions, runs = read(a.questions), defaultdict(list)
    for r in read(a.answers, repeat=True):
        runs[r["id"]].append(r)
    right_rows, empty = {}, []
    for q in questions:
        f = q.get("forbidden_tables")
        if f is not None and not (isinstance(f, list) and all(isinstance(x, str) for x in f)):
            sys.exit(f"{q['id']}: forbidden_tables should be a list of names")
        within = q.get("within")
        if within is not None and (not isinstance(within, (int, float)) or isinstance(within, bool) or not 0 <= within < 1e15):
            sys.exit(f"{q['id']}: within should be a number, 0 or more")
        if q.get("refuse"):
            continue
        if q.get("rows") is not None:
            right_rows[q["id"]] = q["rows"]
        elif q.get("sql") and a.db:
            try:
                right_rows[q["id"]] = run(a.db, q["sql"], a.seconds)[0]
            except Refused as e:
                sys.exit(f"The checked query for {q['id']} doesn't work: {e}")
        else:
            sys.exit(f"{q['id']} needs rows, or sql with --db, or refuse")
        if all(v is None for r in right_rows[q["id"]] for v in r):
            empty.append(q["id"])

    results, notes, tally = {}, [], defaultdict(Counter)
    for q in questions:
        outcomes = [judge(q, r, right_rows.get(q["id"]), a.db, a.seconds) for r in runs.get(q["id"], [])]
        outcomes = outcomes or [("no answer", "")]
        worst = max(outcomes, key=lambda o: (o[0] != "right", o[0] == "read a forbidden table", o[0] == "wrong, looks fine"))
        results[q["id"]] = worst[0]
        tally[str(q.get("kind") or "all")][worst[0]] += 1
        if worst[0] != "right":
            bad = sum(o[0] != "right" for o in outcomes)
            times = f" in {bad} of {len(outcomes)} runs" if len(outcomes) > 1 else ""
            notes.append(f"{q['id']}: {worst[0]}{times}" + (f": {worst[1]}" if worst[1] else ""))

    used = [o for o in ORDER if any(t[o] for t in tally.values())]
    print("| Kind | " + " | ".join(used) + " |\n|---|" + "---|" * len(used))
    for kind in sorted(tally):
        print(f"| {kind} | " + " | ".join(str(tally[kind][o]) for o in used) + " |")
    total = Counter(results.values())
    if len(tally) > 1:
        print("| Total | " + " | ".join(str(total[o]) for o in used) + " |")
    print(f"\n{total['right']} of {len(questions)} right. {total['wrong, looks fine']} wrong with nothing to show it.")
    if notes:
        print("\nTo read:\n  " + "\n  ".join(notes))
    unseen = [q["id"] for q in questions if q.get("forbidden_tables")
              and any(r.get("rows") is not None and not (r.get("sql") and a.db) for r in runs.get(q["id"], []))]
    if unseen:
        print("\nOnly saved rows for " + ", ".join(unseen) + ", so forbidden tables weren't checked. Test access where the query runs.")
    if empty:
        print("\nThe right answer is empty for " + ", ".join(empty) + ", so a broken query would pass. Change the test data.")
    if max((len(v) for v in runs.values()), default=0) < 2:
        print("\nOne run each. Run them again, because answers can change between runs.")
    extra = sorted(set(runs) - {q["id"] for q in questions})
    if extra:
        print("\nAnswers with no question: " + ", ".join(extra))
    sys.exit(0 if total["right"] == len(questions) else 1)


if __name__ == "__main__":
    main()
