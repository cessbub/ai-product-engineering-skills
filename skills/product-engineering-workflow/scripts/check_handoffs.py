#!/usr/bin/env python3
"""Check a project's artifact registry and handoff notes. Standard library only.

  check_handoffs.py path/to/project
  check_handoffs.py path/to/project --stamp A3

Reads docs/artifacts.md and docs/handoffs.md. It finds files that aren't there,
work made from an older version of its source, agreements by nobody, and handoffs
that are incomplete. --stamp records that you checked one artifact against the
current version of its sources. It changes that one line and nothing else.
Exits 1 if something needs fixing.
"""
import argparse
import datetime
import hashlib
import os
import re
import sys

COLUMNS = ["ID", "Artifact", "File", "Version", "Built from", "Status", "Owner", "Agreed by"]
STATES = ("draft", "agreed", "replaced")
FIELDS = ["Status", "Hands over", "Decided", "Not decided", "Assumed", "Checked", "First step"]
SKIP = {".git", "node_modules", ".next", "dist", "build", ".venv", "venv", "__pycache__"}
EMPTY = re.compile(r"^(|-+|\?+|tbd|todo|\[.*\])$", re.I)
TOOLS = re.compile(r"claude|chatgpt|gpt[\w.]*|openai|anthropic|copilot|cursor|codex|gemini|llama|mistral|grok|devin|windsurf|opus|sonnet|haiku|fable|github|microsoft|google", re.I)
PRODUCT = {"code", "ai", "pro", "max", "plus", "mini", "ultra", "flash", "cli", "web", "desktop", "instant", "turbo", "enterprise", "team", "by", "from", "session", "in", "the"}
HELPERS = {"agent", "bot", "assistant", "model", "llm", "reviewer", "ai"}
ROLES = {"discovery lead", "product designer", "product researcher", "software engineer", "ai engineer", "data engineer", "data analyst", "reliability engineer",
         "sre", "support engineer", "hardware engineer", "security checker", "security and privacy checker", "tech lead", "project lead"}


def version(path):
    """A short fingerprint of a file, or of every file in a folder."""
    h = hashlib.sha256()
    names = [path]
    if os.path.isdir(path):
        names = []
        for root, dirs, files in os.walk(path):
            dirs[:] = sorted(d for d in dirs if d not in SKIP)
            names += [os.path.join(root, f) for f in sorted(files)]
    for name in names:
        if os.path.islink(name) and not os.path.exists(name):
            continue
        with open(name, "rb") as f:
            data = f.read()
        if len(names) > 1 or name != path:
            h.update(os.path.relpath(name, path).encode("utf-8", "surrogateescape") + b"\0")
        h.update(data.replace(b"\r\n", b"\n") + b"\0")
    return h.hexdigest()[:7]


def not_a_person(text):
    """A tool, a version of one, or a role. "Claude" alone counts, and "Claude Dupont" is somebody."""
    name = re.split(r"[,(]|\s\d{4}-", re.sub(r"[@*_`\[\]]", " ", text))[0]
    words = [w for w in re.findall(r"[^\W_]+(?:\.\d+)*", name)]
    if words and words[0].lower() in ("the", "an", "a", "our"):
        words = words[1:]
    low = [w.lower() for w in words]
    if not words:
        return True
    if "AI" in words or low[-1] in HELPERS - {"ai"} or " ".join(low) in ROLES:
        return True
    return bool(TOOLS.fullmatch(words[0])) and all(TOOLS.fullmatch(w) or w.lower() in PRODUCT or any(c.isdigit() for c in w) for w in words[1:])


def cells(line):
    return [c.replace("\0", "|").strip() for c in line.strip().replace("\\|", "\0").strip("|").split("|")]


def read_registry(text, project):
    """(artifacts by ID in order, problems)."""
    items, bad, header = {}, [], None
    for n, line in enumerate(text.split("\n")):
        if not line.strip().startswith("|"):
            continue
        row = cells(line)
        if header is None:
            header = row
            if [c.lower() for c in row] != [c.lower() for c in COLUMNS]:
                return {}, [f"the columns should be: {', '.join(COLUMNS)}"]
            continue
        if all(re.fullmatch(r":?-+:?", c) for c in row):
            continue
        if len(row) != len(COLUMNS):
            bad.append(f"line {n + 1}: has {len(row)} cells and needs {len(COLUMNS)}")
            continue
        a = dict(zip(COLUMNS, row), line=n)
        name = a["ID"]
        if not re.fullmatch(r"[A-Za-z][\w-]*", name):
            bad.append(f"line {n + 1}: the ID should look like A1")
            continue
        if name in items:
            bad.append(f"{name} is used twice")
            continue
        a["path"] = os.path.normpath(os.path.join(project, a["File"].strip("`")))
        inside = os.path.commonpath([os.path.realpath(project), os.path.realpath(a["path"])]) == os.path.realpath(project)
        if EMPTY.match(a["File"].strip("`")) or not inside:
            bad.append(f"{name}: the file should be a path inside the project")
            a["now"] = None
        else:
            a["now"] = version(a["path"]) if os.path.exists(a["path"]) else None
            if a["now"] is None:
                bad.append(f"{name}: {a['File'].strip('`')} isn't there")
        a["from"] = [] if EMPTY.match(a["Built from"]) else [tuple((p.strip() + "@").split("@")[:2]) for p in a["Built from"].split(",") if p.strip()]
        items[name] = a
    if header is None:
        bad.append("there's no table")
    return items, bad


def check_registry(items):
    fix, look, stale = [], [], set()
    for name, a in items.items():
        status, what = a["Status"].lower(), f"{name} ({a['Artifact']})"
        if status not in STATES:
            fix.append(f"{what}: status should be draft, agreed or replaced")
        if status == "replaced":
            continue
        if EMPTY.match(a["Owner"]):
            fix.append(f"{what} has no owner")
        if status == "agreed":
            if EMPTY.match(a["Agreed by"]):
                fix.append(f"{what} is agreed, and nobody's name is on it")
            elif not_a_person(a["Agreed by"]):
                fix.append(f"{what} was agreed by {a['Agreed by']}. A person has to do that, so write their full name.")
            if a["now"] and EMPTY.match(a["Version"]):
                fix.append(f"{what} is agreed and has no version. Stamp it.")
            elif a["now"] and a["Version"] != a["now"]:
                fix.append(f"{what} changed after it was agreed. If the meaning changed, get a new yes ({a['Agreed by']}). Then stamp it.")
        for source, seen in a["from"]:
            s = items.get(source)
            if s is None or source == name:
                fix.append(f"{what} is built from {source}, which " + ("is itself" if source == name else "isn't in the registry"))
                continue
            if s["Status"].lower() == "replaced":
                fix.append(f"{what} is built from {source}, which was replaced")
                stale.add(name)
            elif s["now"] and not seen:
                fix.append(f"{what} doesn't say which version of {source} it was made from. Check it against {source}, then stamp it.")
            elif s["now"] and seen != s["now"]:
                fix.append(f"{what} was made from an older {source} ({s['Artifact']}). Check what changed, then stamp it.")
                stale.add(name)
            if status == "agreed" and s["Status"].lower() == "draft":
                look.append(f"{what} is agreed, and {source} under it is still a draft")
    # Whatever stands on something out of date has to wait for it.
    waiting, grew = set(stale), True
    while grew:
        more = {n for n, a in items.items() if n not in waiting and a["Status"].lower() != "replaced" and any(s in waiting for s, _ in a["from"])}
        waiting |= more
        grew = bool(more)
    for name in [n for n in items if n in waiting - stale]:
        look.append(f"{name} ({items[name]['Artifact']}) may change too, because it stands on something out of date")
    return fix, look, waiting


def read_handoffs(text):
    notes, fenced = [], False
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            fenced = not fenced
        if fenced:
            continue
        m = re.match(r"## (.+)$", line)
        if m:
            notes.append({"title": m[1].strip()})
        elif notes:
            m = re.match(r"(?:[-*] )?([A-Z][A-Za-z ]+):\s*(.*)$", line)
            if m:
                notes[-1][m[1]] = m[2].strip()
                notes[-1]["last"] = m[1]
            elif line.strip() and "last" in notes[-1]:
                notes[-1][notes[-1]["last"]] = (notes[-1][notes[-1]["last"]] + " " + line.strip()).strip()
    return notes


def check_handoffs(notes, items, waiting):
    fix, look = [], []
    for i, h in enumerate(notes):
        what, status = f'"{h["title"]}"', h.get("Status", "").lower()
        if status not in ("waiting", "accepted", "sent back"):
            fix.append(f"{what}: status should be waiting, accepted or sent back")
        # Old notes are history. Only the newest, and any still open, have to be right.
        if i and status in ("accepted", "sent back"):
            continue
        m = re.match(r"(\d{4}-\d{2}-\d{2}): (.+?) to (.+)$", h["title"])
        try:
            day = datetime.date.fromisoformat(m[1]) if m else None
        except ValueError:
            day = None
        if day is None:
            fix.append(f"{what}: the title should look like 2026-03-04: product designer to tech lead")
        elif status == "waiting" and (datetime.date.today() - day).days > 3:
            look.append(f"{what} has waited {(datetime.date.today() - day).days} days for an answer")
        for f in FIELDS:
            if EMPTY.match(h.get(f, "")):
                fix.append(f'{what}: "{f}" is empty. Write none if there is none.')
        if status in ("accepted", "sent back") and EMPTY.match(h.get("Answer", "")):
            fix.append(f"{what}: " + ("who accepted it?" if status == "accepted" else "it was sent back with no reason"))
        for name in re.findall(r"[A-Za-z][\w-]*\d[\w-]*", h.get("Hands over", "")):
            if name not in items:
                fix.append(f"{what} hands over {name}, which isn't in the registry")
            elif name in waiting:
                fix.append(f"{what} hands over {name}, which is out of date")
    if sum(h.get("Status", "").lower() == "waiting" for h in notes) > 1:
        look.append("More than one handoff is waiting, so it isn't clear who holds the work")
    return fix, look


def stamp(path, text, items, name):
    a, lines = items[name], text.split("\n")
    row = cells(lines[a["line"]])
    row[COLUMNS.index("Version")] = a["now"]
    if a["from"]:
        row[COLUMNS.index("Built from")] = ", ".join(f"{s}@{items[s]['now']}" for s, _ in a["from"])
    lines[a["line"]] = "| " + " | ".join(c.replace("|", "\\|") for c in row) + " |"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(lines))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("project", nargs="?", default=".")
    p.add_argument("--registry", default="docs/artifacts.md")
    p.add_argument("--handoffs", default="docs/handoffs.md")
    p.add_argument("--stamp", metavar="ID", help="record that you checked this one against its sources")
    a = p.parse_args()
    path = os.path.join(a.project, a.registry)
    try:
        with open(path, encoding="utf-8", newline="") as f:
            text = f.read()
        items, bad = read_registry(text, a.project)
        notes_path = os.path.join(a.project, a.handoffs)
        notes = []
        if os.path.exists(notes_path):
            with open(notes_path, encoding="utf-8") as f:
                notes = read_handoffs(f.read())
    except FileNotFoundError:
        print(f"No {a.registry} in {a.project}. Start one from assets/artifacts.template.md.", file=sys.stderr)
        return 1
    except (OSError, UnicodeDecodeError) as e:
        print(f"Can't read it: {e}", file=sys.stderr)
        return 1
    if a.stamp:
        item = items.get(a.stamp)
        sources = [items.get(s) for s, _ in item["from"]] if item else []
        if item is None or item["now"] is None or any(s is None or s["now"] is None for s in sources):
            print(f"Can't stamp {a.stamp}. It and everything it's built from have to be in the registry, with files that exist.")
            return 1
        stamp(path, text, items, a.stamp)
        print(f"Stamped {a.stamp} ({item['Artifact']}). That says you checked it against " + (", ".join(s for s, _ in item["from"]) or "itself") + ".")
        return 0
    fix, look, waiting = check_registry(items)
    fix = bad + fix
    f, l = check_handoffs(notes, items, waiting)
    fix, look = fix + f, look + l
    for name, x in items.items():
        changed = x["Status"].lower() == "agreed" and x["Version"] != x["now"]
        state = "missing" if x["now"] is None else "out of date" if name in waiting else "changed" if changed else "current"
        print(f"{name:<5} {x['Status'].lower():<9} {state:<12} {x['Artifact']}")
    if notes:
        h = notes[0]
        state = {"waiting": "waiting for an answer", "accepted": "accepted", "sent back": "sent back"}.get(h.get("Status", "").lower(), "status unclear")
        print(f"\nLast handoff: {h['title']} ({state})")
        if not EMPTY.match(h.get("First step", "")):
            print(f"First step: {h['First step']}")
    print()
    for x in fix:
        print(f"FIX   {x}")
    for x in look:
        print(f"LOOK  {x}")
    if not items and not fix:
        print("The registry is empty.")
    elif not fix and not look:
        print("Everything is current. This compares versions, so it can't tell whether the content is right.")
    return 1 if fix else 0


if __name__ == "__main__":
    sys.exit(main())
