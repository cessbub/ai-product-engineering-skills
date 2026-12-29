#!/usr/bin/env python3
"""Check tickets.json against the call transcript, then write it up.
Standard library only.

  check_tickets.py tickets.json transcript.txt
  check_tickets.py tickets.json transcript.txt --md tickets.md --csv tickets.csv

Exits 1 and writes nothing if there is anything to fix.
"""
import argparse
import csv
import datetime
import json
import re
import sys

MARK = "<!-- Written by check_tickets.py. Changes here are lost when it runs again. -->"

LISTS = {
    "tickets": ("T", ["title", "why", "priority_reason"]),
    "client_todos": ("C", ["what", "who"]),
    "decisions": ("D", ["decision"]),
    "questions": ("Q", ["question", "ask", "changes", "if_no_answer"]),
    "assumptions": ("A", ["assumption", "if_wrong"]),
    "parked": (None, ["idea", "why"]),
}
NEEDS_EVIDENCE = ("tickets", "client_todos", "decisions", "parked")
PRIORITIES = ["now", "next", "later"]


def plain(text):
    """Lower case, letters and digits only, single spaces."""
    text = text.lower().replace("\u2019", "'").replace("'", "")
    return " ".join(re.sub(r"[^\w]+", " ", text).split())


def transcript_text(raw):
    """Drop subtitle numbering and timing lines so quotes can span them."""
    lines = []
    for line in raw.splitlines():
        s = line.strip()
        if s == "WEBVTT" or s.isdigit() or "-->" in s:
            continue
        lines.append(re.sub(r"<[^>]+>", "", s))
    return plain(" ".join(lines))


def gaps(raw, minutes=3):
    """Jumps between timestamps, which can mean part of the call is missing."""
    times = []
    for h, m, s in re.findall(r"\b(?:(\d{1,2}):)?(\d{1,2}):(\d{2})\b", raw):
        times.append((int(h or 0) * 3600 + int(m) * 60 + int(s), f"{h + ':' if h else ''}{m}:{s}"))
    return [f"{a[1]} to {b[1]}" for a, b in zip(times, times[1:]) if b[0] - a[0] > minutes * 60]


def quote_found(quote, text):
    parts = [plain(p) for p in re.split(r"\.{3,}|\u2026", quote)]
    parts = [p for p in parts if p]
    if not parts:
        return False
    padded, pos = f" {text} ", 0
    for p in parts:
        i = padded.find(f" {p} ", pos)
        if i < 0:
            return False
        pos = i + len(p) + 1
    return True


TURNS = re.compile(r"\b(not|never|no|nobody|nothing|none|without|unless|except|cannot|"
                   r"(do|does|did|is|are|was|were|wo|ca|could|should|would|has|have|had|must|need)nt)\b")
SHORT_CUT = 8  # words. A longer gap joins two separate remarks.


SURE = re.compile(r"^(not|never|nobody|unless|except|without|cannot|\w+nt)$")


def hidden_turn(quote, text):
    """(word, sure) for a word such as "not" that the quote's dots leave out, or None."""
    parts = [p for p in (plain(p) for p in re.split(r"\.{3,}|\u2026", quote)) if p]
    padded, pos = f" {text} ", 0
    for n, part in enumerate(parts):
        i = padded.find(f" {part} ", pos)
        if i < 0:
            return None
        cut = TURNS.search(padded[pos:i]) if n else None
        if cut:
            return cut[0], bool(SURE.match(cut[0])) and len(padded[pos:i].split()) <= SHORT_CUT
        pos = i + len(part) + 1
    return None


def speakers(raw):
    """{name: everything they said}, when the transcript marks who's speaking as "Ana: ..."."""
    said, who, lines = {}, None, []
    for line in raw.splitlines():
        voice = line.strip().startswith("<v ")
        s = re.sub(r"<[^>]+>", "", re.sub(r"^<v ([^>]+)>", r"\1: ", line.strip()))
        if not s or s == "WEBVTT" or s.isdigit() or "-->" in s:
            continue
        m = re.match(r"(\[?\(?\d{1,2}:\d{2}(?::\d{2})?\)?\]?\s*[-\u2013]?\s*)?([^\W\d_][\w.' -]{0,38}?)(\s*[\[(][^\])]*[\])])?:\s*(.*)$", s)
        lines.append((s, plain(m[2]) if m else None, m[4] if m else s, voice or bool(m and (m[1] or m[3]))))
    # "The problem is this: ..." looks like a name too. A real one has a time beside it, or speaks more than once.
    times = {}
    for _, name, _, _ in lines:
        times[name] = times.get(name, 0) + 1
    timed = {name for _, name, _, sure in lines if name and sure}
    for whole, name, rest, _ in lines:
        real = name and len(name.split()) <= 4 and (name in timed or times[name] > 1)
        who, s = (name, rest) if real else (who, whole)
        if who:
            said[who] = (said.get(who, "") + " " + plain(s)).strip()
    return said


def speaker_doubt(quote, who, said):
    """A reason to look again at who said it, when nobody else clearly did."""
    if not any(quote_found(quote, words) for words in said.values()):
        return "joins the words of more than one person"
    name = plain(who)
    if not any(k == name or name in k.split() or k in name.split() for k in said):
        return f"is credited to {who}, who isn't one of the speakers ({', '.join(sorted(said))})"
    return None


def wrong_speaker(quote, who, said):
    """Who really said it, when that's clear and it isn't the person named."""
    name = plain(who)
    mine = [k for k in said if name and (k == name or name in k.split() or k in name.split() or k.startswith(name + " ") or name.startswith(k + " "))]
    if not mine or any(quote_found(quote, said[k]) for k in mine):
        return None
    others = [k for k in said if k not in mine and quote_found(quote, said[k])]
    return others[0] if others else None


def filled(v):
    return isinstance(v, str) and bool(v.strip())


def good_date(v):
    try:
        datetime.date.fromisoformat(v)
        return True
    except (TypeError, ValueError):
        return False


def check_shape(data):
    """Wrong kinds of value, such as a number where text belongs."""
    if not isinstance(data, dict):
        return ["the file should hold one JSON object"]
    bad = []

    def text(owner, label, *fields):
        for f in fields:
            if owner.get(f) is not None and not isinstance(owner[f], str):
                bad.append(f"{label}: {f} should be text")

    def texts(owner, label, *fields):
        for f in fields:
            v = owner.get(f)
            if v is not None and not (isinstance(v, list) and all(isinstance(x, str) for x in v)):
                bad.append(f"{label}: {f} should be a list of text")

    call = data.get("call")
    if call is not None and not isinstance(call, dict):
        bad.append("call should be an object")
    elif call:
        text(call, "call", "client", "date")
    for name, (_, needed) in LISTS.items():
        items = data.get(name)
        if items is None:
            continue
        if not isinstance(items, list):
            bad.append(f"{name} should be a list")
            continue
        for n, item in enumerate(items, 1):
            label = f"{name} #{n}"
            if not isinstance(item, dict):
                bad.append(f"{label} should be an object")
                continue
            text(item, label, "id", "due", "owner", "kind", "priority", "replaces", *needed)
            texts(item, label, "done_when", "not_included", "blocked_by", "assumptions")
            quotes = item.get("evidence")
            if quotes is None:
                continue
            if not isinstance(quotes, list) or not all(isinstance(q, dict) for q in quotes):
                bad.append(f"{label}: evidence should be a list of objects")
                continue
            for q in quotes:
                text(q, f"{label} evidence", "at", "who", "quote")
    return bad


def check(data, text, said=None, warn=None):
    warn = [] if warn is None else warn
    bad, ids = check_shape(data), {}
    if bad:
        return bad
    if not data.get("tickets"):
        bad.append("there are no tickets")
    if not filled(data.get("summary")):
        bad.append("summary is empty")
    call = data.get("call") or {}
    if call.get("date") and not good_date(call["date"]):
        bad.append("call date should look like 2026-09-14")

    for name, (letter, needed) in LISTS.items():
        for n, item in enumerate(data.get(name) or [], 1):
            label = f"{name} #{n}"
            if letter:
                rid = str(item.get("id") or "")
                label = rid or label
                if not re.fullmatch(letter + r"\d+", rid):
                    bad.append(f"{label}: id should be {letter} and a number")
                elif rid in ids:
                    bad.append(f"{label}: id used twice")
                ids[rid] = item
            for field in needed:
                if not filled(item.get(field)):
                    bad.append(f"{label}: {field} is empty")
            if item.get("due") and not good_date(item["due"]):
                bad.append(f"{label}: due should look like 2026-10-30, or be null")
            quotes = item.get("evidence") or []
            if name in NEEDS_EVIDENCE and not quotes:
                bad.append(f"{label}: no quote from the call")
            for q in quotes:
                if not filled(q.get("quote")):
                    bad.append(f"{label}: a quote is empty")
                elif not quote_found(q["quote"], text):
                    bad.append(f'{label}: not in the transcript: "{q["quote"]}"')
                elif (hidden_turn(q["quote"], text) or ("", False))[1]:
                    bad.append(f'{label}: the dots leave out "{hidden_turn(q["quote"], text)[0]}", which can turn the meaning around: "{q["quote"]}"')
                elif filled(q.get("who")) and said and wrong_speaker(q["quote"], q["who"], said):
                    bad.append(f'{label}: {q["who"]} didn\'t say this, {wrong_speaker(q["quote"], q["who"], said)} did: "{q["quote"]}"')
                else:
                    turn = hidden_turn(q["quote"], text)
                    if turn:
                        warn.append(f'{label}: the dots leave out "{turn[0]}". Does the quote still mean the same? "{q["quote"]}"')
                    doubt = speaker_doubt(q["quote"], q["who"], said) if filled(q.get("who")) and said else None
                    if doubt:
                        warn.append(f'{label}: "{q["quote"]}" {doubt}')

    tickets = data.get("tickets") or []
    for t in tickets:
        tid = t.get("id")
        if t.get("kind") not in ("stated", "implied"):
            bad.append(f"{tid}: kind should be stated or implied")
        if t.get("priority") not in PRIORITIES:
            bad.append(f"{tid}: priority should be now, next or later")
        done = t.get("done_when") or []
        if not done or not all(filled(d) for d in done):
            bad.append(f"{tid}: done_when needs at least one line, and none can be blank")
        for ref in t.get("blocked_by") or []:
            if ref not in ids or ref[0] not in "TCQ":
                bad.append(f"{tid}: blocked_by {ref} is not a ticket, client to-do or question here")
        for ref in t.get("assumptions") or []:
            if ref not in ids or ref[0] != "A":
                bad.append(f"{tid}: assumption {ref} is not in the list")

    blocks = {t.get("id"): [r for r in t.get("blocked_by") or [] if r.startswith("T")] for t in tickets}
    done, path = set(), []

    def walk(i):
        if i in path:
            loop = " > ".join(path[path.index(i):] + [i])
            bad.append(f"these tickets block each other: {loop}")
            return
        if i in done:
            return
        path.append(i)
        for r in blocks.get(i, []):
            walk(r)
        path.pop()
        done.add(i)

    for i in blocks:
        walk(i)
    return bad


def names_of(d):
    names = {}
    for key, field in (("tickets", "title"), ("client_todos", "what"), ("questions", "question")):
        for x in d.get(key) or []:
            names[x["id"]] = x[field]
    return names


def said(item):
    out = []
    for q in item.get("evidence") or []:
        where = ", ".join(x for x in (q.get("who"), q.get("at")) if x)
        out.append(f'"{q["quote"]}"' + (f" ({where})" if where else ""))
    return out


def markdown(d):
    call, L, names = d.get("call") or {}, [], names_of(d)
    title = f"{call.get('client') or 'Client'} call"
    L.append(f"# {title}" + (f", {call['date']}" if call.get("date") else ""))
    L += ["", d["summary"], ""]

    if d.get("questions"):
        L += ["## Questions to settle", "", "| | Question | Who | What it changes | If no answer |", "|---|---|---|---|---|"]
        for q in d["questions"]:
            cells = [q["id"], q["question"], q["ask"], q["changes"], q["if_no_answer"]]
            L.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
        L.append("")
        for q in d["questions"]:
            L += [f"- {q['id']}: {x}" for x in said(q)]
        L.append("")

    L += ["## Tickets", ""]
    for p in PRIORITIES:
        for t in (t for t in d["tickets"] if t["priority"] == p):
            L += [f"### {t['id']}. {t['title']}", ""]
            facts = [f"Priority: {p} ({t['priority_reason']})"]
            facts += [f"{k.capitalize()}: {t[k]}" for k in ("owner", "due") if t.get(k)]
            if t.get("blocked_by"):
                facts.append("Can't finish without: " + "; ".join(f"{names[r]} ({r})" for r in t["blocked_by"]))
            if t.get("assumptions"):
                facts.append("Assumes: " + ", ".join(t["assumptions"]))
            if t["kind"] == "implied":
                facts.append("Not asked for directly, but the work needs it")
            L += [f"- {f}" for f in facts]
            L += ["", f"Why: {t['why']}", "", "Done when:"]
            L += [f"- [ ] {x}" for x in t["done_when"]]
            if t.get("not_included"):
                L += ["", "Not included:"] + [f"- {x}" for x in t["not_included"]]
            L += ["", "From the call:"] + [f"- {x}" for x in said(t)] + [""]

    def section(name, heading, line):
        if d.get(name):
            L.extend([f"## {heading}", ""])
            for item in d[name]:
                L.append("- " + line(item))
                L.extend("  - " + x for x in said(item))
            L.append("")

    section("client_todos", "Waiting on the client",
            lambda c: f"{c['id']}. {c['who']}: {c['what']}" + (f" (by {c['due']})" if c.get("due") else ""))
    section("decisions", "Decisions",
            lambda x: f"{x['id']}. {x['decision']}" + (f". Replaces: {x['replaces']}" if x.get("replaces") else ""))
    section("assumptions", "Assumptions", lambda a: f"{a['id']}. {a['assumption']}. If wrong: {a['if_wrong']}")
    section("parked", "Parked, not being built", lambda x: f"{x['idea']}: {x['why']}")
    return "\n".join(L).rstrip() + "\n"


def safe_cell(v):
    """Stop a spreadsheet from running a cell as a formula."""
    return "'" + v if v[:1] in ("=", "+", "-", "@") else v


CSV_HEAD = ["ID", "Title", "Description", "Priority", "Owner", "Due", "Can't finish without"]


def write_csv(d, path):
    try:
        with open(path, newline="", encoding="utf-8", errors="replace") as f:
            if next(csv.reader(f), CSV_HEAD) != CSV_HEAD:
                sys.exit(f"{path} wasn't written by this script, or comes from an older version. Choose another name, or remove it yourself, so nothing is lost.")
    except FileNotFoundError:
        pass
    except csv.Error:
        sys.exit(f"{path} wasn't written by this script, or comes from an older version. Choose another name, or remove it yourself, so nothing is lost.")
    names = names_of(d)
    assumed = {x["id"]: x["assumption"] for x in d.get("assumptions") or []}
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(CSV_HEAD)
        for t in d["tickets"]:
            body = f"Why: {t['why']}\n\nDone when:\n" + "\n".join(f"- {x}" for x in t["done_when"])
            if t.get("not_included"):
                body += "\n\nNot included:\n" + "\n".join(f"- {x}" for x in t["not_included"])
            if t.get("assumptions"):
                body += "\n\nAssumes:\n" + "\n".join(f"- {assumed[x]}" for x in t["assumptions"])
            body += f"\n\nPriority: {t['priority_reason']}"
            if t["kind"] == "implied":
                body += "\n\nNot asked for directly, but the work needs it."
            blocked = "; ".join(f"{r}: {names[r]}" for r in t.get("blocked_by") or [])
            row = [t["id"], t["title"], body, t["priority"], t.get("owner") or "", t.get("due") or "", blocked]
            w.writerow([safe_cell(c) for c in row])


def save(path, text):
    """Write a report, unless the file holds something this script didn't write."""
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            if f.read(len(MARK)) != MARK:
                sys.exit(f"{path} wasn't written by this script, or comes from an older version. Choose another name, or remove it yourself, so nothing is lost.")
    except FileNotFoundError:
        pass
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{MARK}\n\n{text}")


def main():
    p = argparse.ArgumentParser(description="Check tickets against the call transcript.")
    p.add_argument("tickets")
    p.add_argument("transcript")
    p.add_argument("--md", help="write a readable version here")
    p.add_argument("--csv", help="write a CSV for a ticket tracker here")
    a = p.parse_args()
    try:
        with open(a.tickets, encoding="utf-8") as f:
            data = json.load(f)
        with open(a.transcript, encoding="utf-8-sig", errors="replace") as f:
            raw = f.read()
    except json.JSONDecodeError as e:
        sys.exit(f"{a.tickets} is not valid JSON: line {e.lineno}, {e.msg}")
    except (OSError, UnicodeDecodeError) as e:
        sys.exit(f"Can't read a file: {e}")
    text = transcript_text(raw)
    for g in gaps(raw):
        print(f"Warning: the transcript jumps from {g}. Part of the call may be missing.")

    warn = []
    bad = check(data, text, speakers(raw), warn)
    for w in warn:
        print(f"Look again: {w}")
    if bad:
        sys.exit(f"{len(bad)} to fix:\n  " + "\n  ".join(bad))
    if a.md:
        save(a.md, markdown(data))
    if a.csv:
        write_csv(data, a.csv)
    counts = ", ".join(f"{len(data[k])} {k.replace('_', ' ')}" for k in LISTS if data.get(k))
    print(f"All quotes found and all links work. {counts}." + (f" {len(warn)} to look at again, above." if warn else ""))


if __name__ == "__main__":
    main()
