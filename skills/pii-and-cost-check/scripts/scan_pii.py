#!/usr/bin/env python3
"""Look for personal data in text files and SQLite databases. Standard library only.

  scan_pii.py logs/ evals/ sample.jsonl

Prints masked matches with file and line. Finds patterns only: it can't see
names, addresses or health details. Exits 1 if anything is found.
"""
import argparse
import os
import pathlib
import re
import sqlite3
import sys

SKIP_DIRS = {".git", "node_modules", ".next", "dist", "build", "__pycache__", ".venv", "venv"}
SAFE_DOMAINS = re.compile(r"@([\w-]+\.)*(example\.(com|org|net)|[\w-]+\.(test|example|invalid))$", re.I)
MAX_BYTES = 20_000_000


def digits(s):
    return re.sub(r"\D", "", s)


def luhn(s):
    total = 0
    for i, c in enumerate(reversed(digits(s))):
        n = int(c) * (2 if i % 2 else 1)
        total += n - 9 if n > 9 else n
    return total % 10 == 0


def iban_ok(s):
    s = re.sub(r"\s", "", s).upper()
    if not 15 <= len(s) <= 34:
        return False
    moved = s[4:] + s[:4]
    return int("".join(str(int(c, 36)) for c in moved)) % 97 == 1


# name, pattern, extra test. Earlier rules win when two match the same text.
RULES = [
    ("email", re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b"), lambda m: not SAFE_DOMAINS.search(m)),
    ("bank account (IBAN)", re.compile(r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){2,7}(?: ?[A-Z0-9]{1,3})?\b"), iban_ok),
    ("card number", re.compile(r"(?<![\w.-])[2-6]\d{3}(?:[ -]?\d{4}){2}[ -]?\d{1,7}(?![\w-])"),
     lambda m: 13 <= len(digits(m)) <= 19 and luhn(m)),
    ("card number", re.compile(r"(?<![\w.-])3[47]\d{2}[ -]?\d{6}[ -]?\d{5}(?![\w-])"), luhn),
    ("UK national insurance number",
     re.compile(r"\b(?!BG|GB|NK|KN|TN|NT|ZZ)[A-CEGHJ-PR-TW-Z][A-CEGHJ-NPR-TW-Z] ?\d{2} ?\d{2} ?\d{2} ?[A-D]\b"), None),
    ("US social security number", re.compile(r"(?<![\w-])(?!000|666|9)\d{3}-(?!00)\d{2}-(?!0000)\d{4}(?![\w-])"), None),
    ("Philippine SSS number", re.compile(r"(?<![\w-])\d{2}-\d{7}-\d(?![\w-])"), None),
    ("Philippine TIN", re.compile(r"(?<![\w-])\d{3}-\d{3}-\d{3}(?:-\d{3,5})?(?![\w-])"), None),
    ("phone number", re.compile(r"(?<![\w.+-])(?:\+\d{1,3}[ -]?(?:\(0\)[ -]?)?\d{1,4}(?:[ -]?\d{2,4}){2,4}|0\d{2,4}[ -]?\d{3,4}[ -]?\d{3,4})(?![\w-])"),
     lambda m: 9 <= len(digits(m)) <= 15),
    ("phone number (US or Canada)", re.compile(r"(?<![\w.+-])(?:1[ .-]?)?(?:\([2-9]\d{2}\) ?|[2-9]\d{2}[ .-])[2-9]\d{2}[ .-]\d{4}(?![\w-])"), None),
]
# Ten digits in a row can be anything, so they count only when the line says it's a phone.
BARE_PHONE = re.compile(r"(?<![\w.+-])1?[2-9]\d{2}[2-9]\d{6}(?![\w.-])")
PHONE_WORD = re.compile(r"(?<![a-z])(tel|telephone|mobile|cell|call|sms|text|contact|fax|whatsapp)(?![a-z])|phone|mobile[ _-]?(no|num)|cell[ _-]?(no|num)", re.I)


def mask(s):
    if "@" in s:
        name, domain = s.split("@", 1)
        return f"{name[0]}***@***.{domain.rsplit('.', 1)[-1]}"
    keep = [i for i, c in enumerate(s) if c.isalnum()][-2:]
    return "".join(c if i in keep or not c.isalnum() else "*" for i, c in enumerate(s))


def phone_columns(first):
    """(separator, positions) of phone columns in a table's first line."""
    sep = max(",;\t|", key=first.count)
    names = first.split(sep) if sep in first else [first]
    wide = [i for i, n in enumerate(names) if len(n) < 40 and not re.search(r"\d{4}", n) and PHONE_WORD.search(n)]
    return (sep, wide) if wide else None


def in_phone_column(line, columns):
    if not columns:
        return False
    parts = line.split(columns[0])
    return any(i < len(parts) and BARE_PHONE.fullmatch(parts[i].strip().strip('"')) for i in columns[1])


def scan_line(line, phone=False):
    """(kind, masked text, value without spacing) for each match. `phone` says ten digits here are a phone."""
    taken, found = [], []
    rules = RULES + ([("phone number (US or Canada)", BARE_PHONE, None)] if phone or PHONE_WORD.search(line) else [])
    for name, pattern, ok in rules:
        for m in pattern.finditer(line):
            if any(m.start() < b and a < m.end() for a, b in taken):
                continue
            if ok and not ok(m.group()):
                continue
            taken.append(m.span())
            found.append((name, mask(m.group()), re.sub(r"\W", "", m.group()).lower()))
    return found


def files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        for root, dirs, names in os.walk(p):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            for n in sorted(names):
                yield os.path.join(root, n)


def sqlite_cells(path):
    """Text cells as (place, value). Opens the database read-only."""
    db = sqlite3.connect(pathlib.Path(path).resolve().as_uri() + "?mode=ro", uri=True)
    db.text_factory = lambda b: b.decode("utf-8", errors="replace")
    try:
        tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'")]
        for table in tables:
            rows = db.execute('SELECT * FROM "' + table.replace('"', '""') + '"')
            columns = [c[0] for c in rows.description]
            for n, row in enumerate(rows, 1):
                for column, value in zip(columns, row):
                    if isinstance(value, str):
                        yield f"{table}.{column} row {n}", value
    finally:
        db.close()


def main():
    p = argparse.ArgumentParser(description="Look for personal data in files. Matches are masked.")
    p.add_argument("paths", nargs="+")
    a = p.parse_args()
    missing = [x for x in a.paths if not os.path.exists(x)]
    if missing:
        sys.exit(f"Not found: {', '.join(missing)}")

    counts, distinct, scanned, skipped = {}, {}, 0, []
    for path in files(a.paths):
        try:
            if os.path.getsize(path) > MAX_BYTES:
                skipped.append(f"{path} (over 20 MB)")
                continue
            with open(path, "rb") as f:
                raw = f.read()
        except OSError as e:
            skipped.append(f"{path} ({e.strerror})")
            continue
        if raw.startswith(b"SQLite format 3\0"):
            try:
                pieces = list(sqlite_cells(path))
            except sqlite3.Error as e:
                skipped.append(f"{path} ({e})")
                continue
        elif b"\0" in raw[:8000]:
            skipped.append(f"{path} (not text)")
            continue
        else:
            pieces = enumerate(raw.decode("utf-8", errors="replace").splitlines(), 1)
        scanned += 1
        columns = None
        for n, (place, text) in enumerate(pieces):
            if n == 0 and isinstance(place, int):
                columns = phone_columns(text)
            named = isinstance(place, str) and bool(PHONE_WORD.search(place.split(" row ")[0].split(".")[-1]))
            for name, shown, value in scan_line(text, named or in_phone_column(text, columns)):
                counts[name] = counts.get(name, 0) + 1
                distinct.setdefault(name, set()).add(value)
                print(f"{path}:{place}: {name}: {shown}")

    print(f"\nScanned {scanned} files.")
    if skipped:
        print("Not scanned:\n  " + "\n  ".join(skipped))
    if counts:
        print("Possible personal data: " + ", ".join(
            f"{v} {k} ({len(distinct[k])} different)" for k, v in sorted(counts.items())))
    elif not scanned:
        sys.exit("Nothing could be scanned, so this says nothing about personal data.")
    else:
        print("No matches in what was scanned. It knows emails, IBANs, card numbers, some national IDs, and phone numbers that start with + or 0 or are written like (415) 555-0132. "
              "Ten digits in a row count only where a label or a column says it's a phone. "
              "Names, addresses, health details and other formats still need a person to look.")
    sys.exit(1 if counts else 0)


if __name__ == "__main__":
    main()
