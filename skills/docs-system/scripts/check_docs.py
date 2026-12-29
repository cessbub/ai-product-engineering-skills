#!/usr/bin/env python3
"""Check that a project's docs are connected and complete. Standard library only.

  check_docs.py docs
  check_docs.py docs --md docs/product/traceability.md
  check_docs.py docs --prd path/prd.md --stories path/stories.md --uat path/uat.md

Finds prd.md, user-stories.md and uat.md in the folder by name, and works with
whichever exist. Exits 1 if something is missing or points nowhere.
"""
import argparse
import datetime
import os
import re
import sys
from collections import defaultdict

MARK = "<!-- Written by check_docs.py. Changes here are lost when it runs again. -->"

SKIP = {".git", "node_modules", ".next", "dist", "build", ".venv", "venv", "__pycache__"}
SECTIONS = ["Problem", "People", "Goals", "Not doing", "Requirements", "Risks", "Open questions"]
VAGUE = re.compile(
    r"\b(fast|quick(?:ly)?|eas(?:y|ily)|simpl[ey]|intuitive(?:ly)?|user[- ]friendly|seamless(?:ly)?|robust|flexible|"
    r"proper(?:ly)?|correct(?:ly)?|appropriate(?:ly)?|efficient(?:ly)?|secure(?:ly)?|reasonable|modern|etc|as needed|if possible)\b", re.I)
TECH = re.compile(r"\b(API|endpoint|database|backend|HTTP|JSON|click|tap|press|button|menu|dropdown|navigate to)\b", re.I)
OLD_DAYS = 120


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def items(text, pattern):
    """(match, line number, lines below it) for each heading or bullet that matches."""
    lines, out = text.split("\n"), []
    for n, line in enumerate(lines):
        m = re.match(pattern, line)
        if not m:
            continue
        body = []
        for later in lines[n + 1:]:
            if re.match(pattern, later) or re.match(r"#{1,3} ", later) or (re.match(r"[-*] ", line) and re.match(r"\S", later)):
                break
            body.append(later)
        out.append((m, n + 1, body))
    return out


def field(body, name):
    for line in body:
        m = re.match(rf"\s*(?:- )?{name}:\s*(.*)$", line, re.I)
        if m:
            v = m[1].strip()
            return "" if re.fullmatch(r"\[[^\]]*\]", v) else v
    return None


class Report:
    def __init__(self):
        self.fix, self.look = [], []


def check_prd(path, r):
    text, reqs = read(path), {}
    name = os.path.basename(path)
    heads = [h.strip().lower() for h in re.findall(r"^##+ (.+)$", text, re.M)]
    for s in SECTIONS:
        if not any(h.startswith(s.lower()) for h in heads):
            r.fix.append(f'{name}: no "{s}" section')
    shape = r"[-*] (?:\[[ xX]\] )?\**(R\d+)\** ?\((?i:(must|should|could))\)\**: ?\**(.+)$"
    for m, n, body in items(text, shape):
        rid, level, what = m[1], m[2].lower(), m[3]
        if rid in reqs:
            r.fix.append(f"{name} line {n}: {rid} is used twice")
        reqs[rid] = {"level": level, "text": what.strip()}
        if not field(body, "Check"):
            r.fix.append(f"{name} line {n}: {rid} has no Check, so nobody can tell if it's met")
        source = field(body, "Source")
        if not source:
            r.fix.append(f"{name} line {n}: {rid} has no Source")
        elif source.lower().startswith("assum"):
            r.look.append(f"{name} line {n}: {rid} is only assumed. Ask someone before building it.")
        if VAGUE.search(what) and not re.search(r"\d", what):
            r.look.append(f"{name} line {n}: {rid} says \"{VAGUE.search(what)[0]}\". What would someone see or measure?")
        if re.search(r"\band\b.+\band\b", what):
            r.look.append(f"{name} line {n}: {rid} may be more than one requirement")
    for n, line in enumerate(text.split("\n"), 1):
        m = re.match(r"\s*([-*+]|\d+\.|\||#+)?\s*(?:\[[ xX]\]\s*)?\**(R\d+)\b(?!\s*[,;])", line)
        if m and m[2] not in reqs:
            # In a list or a table it's meant as a requirement. In a sentence it may only be mentioned.
            (r.fix if m[1] else r.look).append(f"{name} line {n}: can't read {m[2]}, so it wasn't checked. If it's a requirement, write it as \"- {m[2]} (must): ...\"")
    if not reqs:
        r.fix.append(f"{name}: no requirements found. Write them as \"- R1 (must): ...\"")
    musts = sum(v["level"] == "must" for v in reqs.values())
    if len(reqs) >= 6 and musts / len(reqs) > 0.7:
        r.look.append(f"{name}: {musts} of {len(reqs)} requirements are musts. Which would really delay the launch?")
    return reqs


def check_stories(path, r, reqs):
    text, stories = read(path), {}
    name = os.path.basename(path)
    for m, n, body in items(text, r"### (US-\d+)\. (.+)$"):
        sid, joined = m[1], " ".join(body)
        if sid in stories:
            r.fix.append(f"{name} line {n}: {sid} is used twice")
        story = stories[sid] = {"title": m[2].strip(), "acs": {}, "reqs": [], "level": (field(body, "Priority") or "").lower()}
        if not re.search(r"\bAs an? .+? I (want|need) .+? so that .+", joined, re.I):
            r.fix.append(f"{name} line {n}: {sid} needs \"As a ..., I want ..., so that ...\"")
        elif re.search(r"\bAs an? (user|person)\b", joined, re.I):
            r.look.append(f"{name} line {n}: {sid} says \"user\". Which one?")
        linked = field(body, "Requirements")
        story["reqs"] = re.findall(r"\bR\d+\b", linked or "")
        if not story["reqs"]:
            r.fix.append(f"{name} line {n}: {sid} isn't linked to a requirement")
        for x in story["reqs"]:
            if reqs is not None and x not in reqs:
                r.fix.append(f"{name} line {n}: {sid} points to {x}, which isn't in the PRD")
        for k, line in enumerate(body, n + 1):
            a = re.match(r"\s*- (?:\[[ xX]\] )?(AC\d+):\s*(.+)$", line)
            if not a:
                continue
            if a[1] in story["acs"]:
                r.fix.append(f"{name} line {k}: {sid} {a[1]} is used twice")
            story["acs"][a[1]] = a[2]
            if not re.search(r"\bgiven\b.+\bwhen\b.+\bthen\b.+", a[2], re.I):
                r.fix.append(f"{name} line {k}: {sid} {a[1]} needs given, when and then")
            if VAGUE.search(a[2]):
                r.look.append(f"{name} line {k}: {sid} {a[1]} says \"{VAGUE.search(a[2])[0]}\". What would someone see?")
        if not story["acs"]:
            r.fix.append(f"{name} line {n}: {sid} has no acceptance criteria")
        elif len(story["acs"]) == 1:
            r.look.append(f"{name} line {n}: {sid} has one criterion. What happens when it goes wrong?")
    if not stories:
        r.fix.append(f"{name}: no stories found. Write them as \"### US-1. ...\"")
    for rid, req in (reqs or {}).items():
        if stories and not any(rid in s["reqs"] for s in stories.values()):
            (r.fix if req["level"] == "must" else r.look).append(f"{rid} ({req['level']}) has no story: {req['text'][:70]}")
    return stories


def check_uat(path, r, stories):
    text, tests = read(path), {}
    name = os.path.basename(path)
    for m, n, body in items(text, r"### (UAT-\d+)\. (.+)$"):
        tid = m[1]
        if tid in tests:
            r.fix.append(f"{name} line {n}: {tid} is used twice")
        covers, current = [], None
        for word in re.findall(r"US-\d+|AC\d+", field(body, "Covers") or ""):
            if word.startswith("US-"):
                current = word
            elif current:
                covers.append((current, word))
        result = (field(body, "Result") or "").lower()
        tests[tid] = {"title": m[2].strip(), "covers": covers, "result": result}
        if not covers:
            r.fix.append(f"{name} line {n}: {tid} doesn't say which criteria it covers, such as \"US-1 AC1\"")
        for s, ac in covers:
            if stories is not None and ac not in stories.get(s, {}).get("acs", {}):
                r.fix.append(f"{name} line {n}: {tid} covers {s} {ac}, which doesn't exist")
        for f in ("Person", "Situation", "Task", "Worked if"):
            if not field(body, f):
                r.fix.append(f"{name} line {n}: {tid} has no {f}")
        hint = TECH.search(field(body, "Task") or "")
        if hint:
            r.look.append(f"{name} line {n}: {tid} task says \"{hint[0]}\". Give the goal and leave out the steps.")
        if not re.match(r"(not run|pass|fail|blocked)\b", result):
            r.fix.append(f"{name} line {n}: {tid} result should be not run, pass, fail or blocked")
        elif not result.startswith("not run") and not field(body, "Run by"):
            r.fix.append(f"{name} line {n}: {tid} has a result and no \"Run by\". Who did it, and when?")
        elif re.search(r"\b(claude|ai|agent|gpt|gemini)\b", field(body, "Run by") or "", re.I) and not result.startswith("not run"):
            r.fix.append(f"{name} line {n}: {tid} was run by an AI. That's a rehearsal, so the result is still \"not run\".")
            tests[tid]["result"] = "not run"
    if not tests:
        r.fix.append(f"{name}: no scenarios found. Write them as \"### UAT-1. ...\"")
    covered = {c for t in tests.values() for c in t["covers"]}
    for sid, s in (stories or {}).items():
        gaps = [ac for ac in s["acs"] if (sid, ac) not in covered]
        if tests and gaps:
            whole = len(gaps) == len(s["acs"])
            (r.fix if whole and s["level"].startswith("must") else r.look).append(
                f"{sid} has no test for {', '.join(gaps)}: {s['title'][:60]}")
    return tests


def check_pages(folder, r, skip):
    pages = []
    for root, dirs, names in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        pages += [os.path.join(root, x) for x in sorted(names) if x.endswith(".md")]
    home = os.path.join(folder, "README.md")
    mapped = set()
    for page in pages:
        code = False
        for n, line in enumerate(read(page).split("\n"), 1):
            code = code != line.lstrip().startswith("```")
            for link in [] if code else re.findall(r"\]\(<?([^)\s>#]+)", line):
                if re.match(r"[a-z]+:", link):
                    continue
                target = os.path.normpath(os.path.join(os.path.dirname(page), link.replace("%20", " ")))
                if page == home:
                    mapped.add(target)
                if not os.path.exists(target):
                    r.fix.append(f"{os.path.relpath(page, folder)} line {n}: {link} isn't there")
    if home not in pages:
        r.look.append("No README.md map in the docs folder, so readers can't tell which pages to trust")
        return
    for page in pages:
        if page != home and page != skip and os.path.normpath(page) not in mapped and os.path.dirname(os.path.normpath(page)) not in mapped:
            r.look.append(f"{os.path.relpath(page, folder)} isn't on the map in README.md")
    for n, line in enumerate(read(home).split("\n"), 1):
        dates = re.findall(r"\b20\d\d-\d\d-\d\d\b", line)
        if line.startswith("|") and dates:
            try:
                days = (datetime.date.today() - datetime.date.fromisoformat(dates[-1])).days
            except ValueError:
                r.fix.append(f"README.md line {n}: {dates[-1]} isn't a date")
                continue
            if days > OLD_DAYS:
                r.look.append(f"README.md line {n}: last tried {days} days ago: {line[2:50].split('|')[0].strip()}")


def table(reqs, stories, tests):
    out = ["# What's covered", "",
           "| Requirement | Level | Stories | Tests | Result |", "|---|---|---|---|---|"]
    by_story = defaultdict(set)
    for tid, t in tests.items():
        for s, _ in t["covers"]:
            by_story[s].add(tid)
    rank = lambda x: int(re.search(r"\d+", x)[0])
    for rid, req in reqs.items():
        mine = [s for s in stories if rid in stories[s]["reqs"]]
        runs = sorted({t for s in mine for t in by_story[s]}, key=rank)
        results = [tests[t]["result"].split()[0] if tests[t]["result"] else "?" for t in runs]
        covered = {c for t in tests.values() for c in t["covers"]}
        untested = any((s, ac) not in covered for s in mine for ac in stories[s]["acs"])
        state = ("no test" if not runs else "failed" if "fail" in results else "not all run" if not all(x == "pass" for x in results)
                 else "partly tested" if untested else "passed")
        text = req["text"].replace("|", "\\|")
        out.append(f"| {rid}. {text} | {req['level']} | {', '.join(mine) or 'none'} | {', '.join(runs) or 'none'} | {state} |")
    return "\n".join(out) + "\n"


def save(path, text):
    """Write a report, unless the file holds something this script didn't write."""
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            start = f.read(200)
            if not start.startswith((MARK, "# What's covered\n\nWritten by check_docs.py")):
                sys.exit(f"{path} wasn't written by this script, or comes from an older version. Choose another name, or remove it yourself, so nothing is lost.")
    except FileNotFoundError:
        pass
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{MARK}\n\n{text}")


def main():
    p = argparse.ArgumentParser(description="Check that a project's docs are connected and complete.")
    p.add_argument("folder")
    p.add_argument("--prd")
    p.add_argument("--stories")
    p.add_argument("--uat")
    p.add_argument("--md", help="write the coverage table here")
    a = p.parse_args()
    if not os.path.isdir(a.folder):
        sys.exit(f"{a.folder} is not a folder")

    def find(given, *names):
        if given:
            if not os.path.isfile(given):
                sys.exit(f"{given} isn't there")
            return given
        for root, dirs, files in os.walk(a.folder):
            dirs[:] = sorted(d for d in dirs if d not in SKIP)
            for name in names:
                if name in [f.lower() for f in files]:
                    return os.path.join(root, next(f for f in files if f.lower() == name))
        return None

    r = Report()
    prd, stories, uat = find(a.prd, "prd.md"), find(a.stories, "user-stories.md", "stories.md"), find(a.uat, "uat.md")
    reqs = check_prd(prd, r) if prd else None
    found = check_stories(stories, r, reqs) if stories else None
    tests = check_uat(uat, r, found) if uat else None
    check_pages(a.folder, r, os.path.normpath(a.md) if a.md else None)

    counts = [f"{len(x)} {n}" for x, n in ((reqs, "requirements"), (found, "stories"), (tests, "test scenarios")) if x is not None]
    print("Found " + (", ".join(counts) if counts else "no prd.md, user-stories.md or uat.md") + ".")
    if tests:
        results = [t["result"].split()[0] if t["result"] else "?" for t in tests.values()]
        run = sum(x in ("pass", "fail", "blocked") for x in results)
        print(f"Tests run by a person: {run} of {len(tests)}. Passed: {results.count('pass')}. Failed: {results.count('fail')}.")
    print()
    for x in r.fix:
        print(f"FIX   {x}")
    for x in r.look:
        print(f"LOOK  {x}")
    if not r.fix and not r.look:
        print("Everything is connected. That means nothing was forgotten by accident, not that it's right.")
    if a.md and reqs is not None:
        save(a.md, table(reqs, found or {}, tests or {}))
        print(f"\nWrote {a.md}")
    sys.exit(1 if r.fix else 0)


if __name__ == "__main__":
    main()
