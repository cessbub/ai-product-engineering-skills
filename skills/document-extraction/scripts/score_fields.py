#!/usr/bin/env python3
"""Score extracted fields against answers typed by a person. Standard library only.

  score_fields.py truth.jsonl outputs.jsonl
  score_fields.py truth.jsonl outputs.jsonl --match total=money,vendor=text --by supplier
  score_fields.py truth.jsonl outputs.jsonl --rows items=description --match items.amount=money

truth.jsonl    {"id": "d1", "supplier": "Oakley", "fields": {"total": 90, "po": null}}
outputs.jsonl  {"id": "d1", "status": "review", "fields": {"total": 90, "po": null}}

A field can also be {"value": 90, "quote": "Total: 90.00"}. "status" is "ok" or
"review", and says whether the document went to a person.

--rows scores a table: {"items": [{"description": "Oak shelf", "amount": 80}]}. Rows are
paired by the column you name, and rows that are missing or shouldn't be there are counted.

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
        text = str(v).strip()
        if re.search(r",\d{1,2}$", text):  # 12,50 and 1.200,50: the comma is the decimal point
            text = text.replace(".", "").replace(",", ".")
        return float(text.replace(",", "")) if not isinstance(v, bool) else None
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


def table(v):
    """A list of rows, whatever was given. A row that isn't an object is kept, so it counts as an extra one."""
    v = plain(v)
    return [r if isinstance(r, dict) else {} for r in v] if isinstance(v, list) else []


def grade_rows(field, key, want, got, how):
    """(column, result, wanted, got) for each cell, and for each row as a whole."""
    tidy = lambda r: re.sub(r"[\W_]+", "", str(plain(r.get(key)))).lower()
    left = list(got)
    for row in want:
        # Of rows with the same name, take the one that agrees on most columns.
        same_name = [g for g in left if tidy(g) == tidy(row)]
        if not same_name:
            yield f"{field} (rows)", "missed", plain(row.get(key)), None
            continue
        fits = lambda g: sum(grade(plain(v), plain(g.get(c)), how.get(f"{field}.{c}", "exact")) in ("right", "correctly empty") for c, v in row.items())
        best = max(same_name, key=fits)
        del left[next(i for i, g in enumerate(left) if g is best)]
        yield f"{field} (rows)", "right", None, None
        for column, answer in row.items():
            if column != key:
                a, b = plain(answer), plain(best.get(column))
                yield f"{field}.{column}", grade(a, b, how.get(f"{field}.{column}", "exact")), a, b
        for column in best:
            if column not in row and column != "quote" and plain(best[column]) is not None:
                yield f"{field}.{column}", "made up", None, plain(best[column])
    for extra in left:
        yield f"{field} (rows)", "made up", None, plain(extra.get(key))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("truth")
    p.add_argument("outputs")
    p.add_argument("--match", default="", help="such as total=money,vendor=text")
    p.add_argument("--by", metavar="FIELD", help="also show documents per group, such as supplier")
    p.add_argument("--rows", default="", help="a table field and the column that names each row, such as items=description")
    a = p.parse_args()
    tables = {}
    for part in filter(None, a.rows.split(",")):
        name, _, key = part.partition("=")
        if not name or not key:
            sys.exit("--rows should look like items=description")
        tables[name] = key
    how = {}
    for part in filter(None, a.match.split(",")):
        name, _, kind = part.partition("=")
        if kind not in ("exact", "money", "text"):
            sys.exit("--match should look like total=money,vendor=text")
        how[name] = kind

    truth, outputs = read(a.truth), read(a.outputs)
    names = list(dict.fromkeys(f for t in truth.values() for f in t["fields"]))
    for name in tables:
        if name not in names:
            sys.exit(f"--rows names {name}, which isn't in the answers")
        if any(plain(t["fields"].get(name)) is not None and not isinstance(plain(t["fields"].get(name)), list) for t in truth.values()):
            sys.exit(f"--rows needs {name} to be a list of rows in the answers")
        columns = dict.fromkeys(c for t in truth.values() for r in table(t["fields"].get(name)) for c in r if c != tables[name])
        at = names.index(name)
        names[at:at + 1] = [f"{name} (rows)", *(f"{name}.{c}" for c in columns)]
    flat = sorted(f for t in truth.values() for f, v in t["fields"].items() if f not in tables and isinstance(plain(v), list))
    if flat:
        print(f"{flat[0]} is a list, and is compared as a whole. Use --rows {flat[0]}=COLUMN to score each row.\n")
    unknown = sorted(set(how) - set(names))
    if unknown:
        sys.exit(f"--match names fields that aren't in the answers: {', '.join(unknown)}")

    counts, slipped, slipped_docs, wrong_docs = defaultdict(Counter), [], set(), set()
    unscored = set()
    done = [d for d in truth if d in outputs]
    absent = [d for d in truth if d not in outputs]
    for doc in done:
        out = outputs[doc]
        graded = []
        for field, answer in truth[doc]["fields"].items():
            if field in tables:
                graded += grade_rows(field, tables[field], table(answer), table(out["fields"].get(field)), how)
            else:
                want, got = plain(answer), plain(out["fields"].get(field))
                graded.append((field, grade(want, got, how.get(field, "exact")), want, got))
        # The person's answers may leave a field out because the document doesn't have it.
        for field, value in out["fields"].items():
            if field not in truth[doc]["fields"] and field not in tables and plain(value) is not None:
                (graded.append((field, "made up", None, plain(value))) if field in names else unscored.add(field))
        for field, result, want, got in graded:
            if field not in names:
                unscored.add(field)
                continue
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
            top = "" if any(d in wrong_docs for d in docs) else f"up to {min(100, 300 / len(docs)):.0f}%"
            print(f"| {g} | {len(docs)} | {sum(d not in wrong_docs for d in docs)} | {unseen} | {top} |")
        print("Let a group skip review only if everything was right, and the last column is low enough for you. With review gone, the mistakes a person catches today get through.")
    if unscored:
        print("\nNot scored, because your answers never mention them: " + ", ".join(sorted(unscored)))
    extra = [d for d in outputs if d not in truth]
    if extra:
        print("\nNot scored, because there's no answer for: " + ", ".join(extra[:10]) + (" and more" if len(extra) > 10 else ""))
    if absent:
        print("\nNo output for: " + ", ".join(absent))
    if len(done) < 20:
        print(f"\nOnly {len(done)} documents, so treat these as a first look.")
    sys.exit(1 if slipped or absent else 0)


if __name__ == "__main__":
    main()
