#!/usr/bin/env python3
"""Check whether progress.md can still be trusted. Standard library only.

  check_progress.py path/to/project
  check_progress.py path/to/project --file docs/progress.md

Looks for missing lines, "done" items with no proof, proof files that aren't
there, and work done after the last update. Exits 1 if something needs fixing.
"""
import argparse
import datetime
import os
import re
import subprocess
import sys

NEEDED = ["Updated", "Goal", "Stage", "Next step", "Waiting on"]
SKIP = {".git", "node_modules", ".next", "dist", "build", ".venv", "venv", "__pycache__"}
MAX_LINES = 80


def git(repo, *args):
    try:
        r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def sections(text):
    out, name = {"": []}, ""
    for n, line in enumerate(text.split("\n"), 1):
        if line.startswith("## "):
            name = line[3:].strip().lower()
            out[name] = []
        else:
            out[name].append((n, line))
    return out


def looks_like_file(s):
    return bool(re.fullmatch(r"[\w./-]+", s)) and ("/" in s or re.search(r"\.[a-z]{1,6}$", s)) and not s.startswith("http")


def main():
    p = argparse.ArgumentParser(description="Check whether progress.md can still be trusted.")
    p.add_argument("project", nargs="?", default=".")
    p.add_argument("--file", default="progress.md", help="where it is, from the project folder")
    a = p.parse_args()
    path = os.path.join(a.project, a.file)
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        sys.exit(f"No {a.file} in {a.project}. Start one from assets/progress.template.md.")

    fix, look, parts = [], [], sections(text)
    head = {}
    for _, line in parts[""]:
        m = re.match(r"([A-Z][A-Za-z ]+):\s*(.*)$", line)
        if m:
            head[m[1]] = m[2].strip()
    for name in NEEDED:
        if not head.get(name) or head[name].startswith("["):
            fix.append(f'"{name}" is missing or empty')
    if re.search(r";|\band then\b|\d\)|\d\. ", head.get("Next step", "")):
        look.append("Next step looks like more than one thing. Keep the first.")

    updated = None
    try:
        updated = datetime.date.fromisoformat(head.get("Updated", ""))
    except ValueError:
        if head.get("Updated") and not head["Updated"].startswith("["):
            fix.append("Updated should look like 2026-12-29")
    if updated and updated > datetime.date.today():
        fix.append(f"Updated is in the future ({updated})")

    for n, line in parts.get("done", []):
        if not re.match(r"\s*[-*] ", line):
            continue
        m = re.search(r"\bProof:\s*(.+)$", line)
        if not m:
            fix.append(f"line {n}: done, with no proof: {line.strip()[:70]}")
            continue
        for s in re.findall(r"`([^`]+)`", m[1]):
            for word in s.split() if " " in s else [s]:
                name = re.sub(r":\d+(-\d+)?$", "", word)
                if looks_like_file(name) and not os.path.exists(os.path.join(a.project, name)):
                    fix.append(f"line {n}: the proof {name} isn't there")
    for n, line in parts.get("assumed", []):
        if re.match(r"\s*[-*] ", line) and "if wrong" not in line.lower():
            look.append(f"line {n}: say what breaks if this is wrong: {line.strip()[:60]}")
    if len(text.split("\n")) > MAX_LINES:
        look.append(f"{len(text.splitlines())} lines. Move old items out, so it can be read in a minute.")

    if updated:
        after = (updated + datetime.timedelta(days=1)).isoformat()
        log = git(a.project, "log", f"--since={after}T00:00:00", "--format=%cs %h %s", "--", ".")
        if log:
            commits = log.split("\n")
            look.append(f"{len(commits)} commits since it was updated:\n    " + "\n    ".join(commits[:5]))
        if git(a.project, "rev-parse", "--git-dir") is None:
            look.append("Not a git repository, so changes since the update can't be seen")
        status = git(a.project, "status", "--porcelain", "--", ".")
        if status:
            look.append(f"{len(status.splitlines())} files changed and not committed")
        newer = []
        for root, dirs, names in os.walk(a.project):
            dirs[:] = [d for d in dirs if d not in SKIP]
            for name in names:
                m = re.search(r"(20\d\d-\d\d-\d\d)", name)
                if m and m[1] > updated.isoformat():
                    newer.append(os.path.relpath(os.path.join(root, name), a.project))
        if newer:
            look.append("Notes dated after it was updated: " + ", ".join(sorted(newer)[:5]))
        days = (datetime.date.today() - updated).days
        if days > 14:
            look.append(f"Updated {days} days ago")

    print(f"Next step: {head.get('Next step') or 'not written'}")
    print(f"Waiting on: {head.get('Waiting on') or 'not written'}\n")
    for x in fix:
        print(f"FIX   {x}")
    for x in look:
        print(f"LOOK  {x}")
    if not fix and not look:
        print("Nothing wrong in the file itself. This doesn't run your tests, so run them too.")
    else:
        print("\nCheck these before you follow the next step. Newer notes and code win over this file.")
    sys.exit(1 if fix else 0)


if __name__ == "__main__":
    main()
