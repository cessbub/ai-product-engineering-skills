#!/usr/bin/env python3
"""Check a RAID log, or a RACI table, written in Markdown. Standard library only.

  check_raid.py docs/raid.md
  check_raid.py docs/roles.md
  check_raid.py docs/raid.md --today 2026-03-12

A RACI table has "Work" as its first heading and a person in each other column.
Exits 1 if something has to be fixed, or the file has nothing to check.
"""
import argparse
import datetime
import re
import sys

KINDS = {"risks": ("What could happen", "Early sign", "What we do"), "assumptions": ("We assume", "If it's wrong", "How to check"),
         "issues": ("What's wrong", "Next step"), "dependencies": ("We need", "From", "Holds up")}
EMPTY = re.compile(r"^(|-+|\?+|n/?a|none|tbd|tbc|todo|unknown|\[.*\])$", re.I)
SEVERAL = re.compile(r",|/|&|\+|\band\b|\bor\b", re.I)
GROUPS = re.compile(r"^(the\s+)?(team|everyone|everybody|all|us|we|them|it|client|dev(eloper)?s|engineering|finance|management|legal|sales|support|marketing|operations|ops|hr)$|\b(team|department|dept|group|squad|staff|people)$", re.I)


def tables(text):
    """(heading, [columns], [(line number, [cells])]) for each table in the file."""
    found, heading, rows, fenced = [], "", None, False
    lines = text.split("\n") + [""]
    for n, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("```"):
            fenced = not fenced
        # The outer pipes are optional in Markdown, so a line of dashes and pipes below also makes a table.
        divider = lambda x: "|" in x and "-" in x and re.fullmatch(r"[\s|:-]+", x)
        if not fenced and (s.startswith("|") or "|" in s and (rows is not None or n < len(lines) and divider(lines[n]))):
            cells = [c.replace("\0", "|").strip().strip("*").strip() for c in s.replace("\\|", "\0").strip("|").split("|")]
            if rows is None:
                rows = [(n, cells)]
            elif not all(re.fullmatch(r":?-+:?", c) for c in cells):
                rows.append((n, cells))
        else:
            if rows:
                found.append((heading, rows[0][1], rows[1:]))
            rows = None
            m = re.match(r"#{1,6}\s+(.+)", s)
            if m and not fenced:
                heading = m[1].strip()
    return found


def check_raid(kind, columns, rows, today):
    fix, look, live = [], [], []
    at = {c.lower(): i for i, c in enumerate(columns)}
    need = ("ID", *KINDS[kind], "Owner", "Date", "Status")
    missing = [c for c in need if c.lower() not in at]
    if missing:
        return [f"{kind}: the table has no column called {', '.join(missing)}"], [], []
    seen = set()
    for n, cells in rows:
        get = lambda name: cells[at[name.lower()]] if at[name.lower()] < len(cells) else ""
        name = get("ID") if not EMPTY.match(get("ID")) else f"line {n}"
        if name in seen:
            fix.append(f"{name} is used twice in {kind}")
        seen.add(name)
        if len(cells) != len(columns):
            fix.append(f"{name}: the row has {len(cells)} cells and the table has {len(columns)}")
        status = get("Status").lower()
        if status == "closed":
            continue
        if status != "open":
            fix.append(f"{name}: status should be open or closed")
        main = get(KINDS[kind][0])
        for c in KINDS[kind]:
            if EMPTY.match(get(c)):
                fix.append(f"{name}: \"{c}\" is empty")
        owner = get("Owner")
        if EMPTY.match(owner):
            fix.append(f"{name} has no owner")
        elif SEVERAL.search(owner):
            fix.append(f"{name} has more than one owner ({owner}). Name one.")
        elif GROUPS.search(owner):
            fix.append(f"{name}: \"{owner}\" isn't a person. Who would you call?")
        date = None
        try:
            date = datetime.datetime.strptime(get("Date"), "%Y-%m-%d").date()
        except ValueError:
            fix.append(f"{name}: the date should look like 2026-03-12")
        if date and date < today:
            days = (today - date).days
            fix.append(f"{name} is {days} day{'s' if days != 1 else ''} overdue ({owner}): {main}")
        elif date and (date - today).days <= 7:
            look.append(f"{name} is due {date} ({owner}): {main}")
        live.append((kind, name))
    return fix, look, live


def check_raci(columns, rows):
    fix, look, held = [], [], {}
    people = columns[1:]
    for p in people:
        if EMPTY.match(p):
            fix.append("a column has no name")
        elif GROUPS.search(p):
            look.append(f"\"{p}\" isn't a person. Who would you call?")
    for n, cells in rows:
        work = cells[0] or f"line {n}"
        letters = [re.findall(r"[A-Z]", c.upper()) for c in cells[1:len(columns)]]
        odd = sorted({x for group in letters for x in group} - set("RACI"))
        if odd:
            fix.append(f"{work}: {', '.join(odd)} isn't one of R, A, C, I")
        holders = [p for p, group in zip(people, letters) if "A" in group]
        if len(holders) != 1:
            fix.append(f"{work}: " + ("nobody is accountable" if not holders else f"{len(holders)} people are accountable ({', '.join(holders)}). Choose one."))
        for p in holders:
            held.setdefault(p, []).append(work)
        if not any("R" in group for group in letters):
            fix.append(f"{work}: nobody is doing it")
        asked = sum("C" in group for group in letters)
        if asked > 3:
            look.append(f"{work}: {asked} people are asked first, so it'll be slow")
    for p, works in held.items():
        if len(rows) >= 4 and len(works) > len(rows) * 0.6:
            look.append(f"{p} is accountable for {len(works)} of {len(rows)}. What happens when they're away?")
    return fix, look


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--today", help="a date such as 2026-03-12, for trying it out")
    a = p.parse_args()
    try:
        today = datetime.datetime.strptime(a.today, "%Y-%m-%d").date() if a.today else datetime.date.today()
    except ValueError:
        p.error("--today should look like 2026-03-12")
    try:
        with open(a.file, encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Can't read {a.file}: {e}", file=sys.stderr)
        return 1
    fix, look, live, known, unknown = [], [], [], 0, []
    for heading, columns, rows in tables(text):
        if columns and columns[0].lower() == "work" and len(columns) > 1:
            known += 1
            f, l = check_raci(columns, rows)
            fix, look = fix + f, look + l
        elif heading.lower() in KINDS:
            known += 1
            f, l, o = check_raid(heading.lower(), columns, rows, today)
            fix, look, live = fix + f, look + l, live + o
        elif rows and columns[0]:  # a table with no first heading is a key, such as what high and low mean
            kept = {c.lower() for c in columns} & {"owner", "status", "next step", "what's wrong"}
            (unknown if kept else look).append(f"The table under \"{heading or 'no heading'}\" wasn't checked ({len(rows)} rows). Use the heading Risks, Assumptions, Issues or Dependencies, or start the first column with Work.")
    if not known:
        print("No RAID or RACI table found. The headings should be Risks, Assumptions, Issues and Dependencies, or the first column Work.")
        return 1
    fix += unknown
    if len(live) > 15:
        look.append(f"{len(live)} open lines is a lot to follow. Close or merge some.")
    if live:
        print("Open: " + ", ".join(f"{sum(k == kind for k, _ in live)} {kind}" for kind in KINDS) + "\n")
    for x in fix:
        print(f"FIX   {x}")
    for x in look:
        print(f"LOOK  {x}")
    if not fix and not look:
        print("Nothing to fix. It only checks the form, so ask yourself what's missing.")
    return 1 if fix else 0


if __name__ == "__main__":
    sys.exit(main())
