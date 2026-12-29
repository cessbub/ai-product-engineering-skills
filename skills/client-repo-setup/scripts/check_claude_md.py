#!/usr/bin/env python3
"""Find stale lines in a repo's CLAUDE.md files. Standard library only.

  check_claude_md.py path/to/repo

Checks that the file paths and package scripts they name exist, and that no
template text is left. Exits 1 if anything needs fixing.
"""
import argparse
import json
import os
import re
import sys

SKIP = {".git", "node_modules", ".next", "dist", "build", ".venv", "venv", "worktrees"}
MAX_LINES = 150
KNOWN = r"md|mdx|json|jsonc|ts|tsx|js|jsx|mjs|cjs|mts|py|sql|ya?ml|toml|css|html|sh|txt|csv|jsonl|swift|kt|go|rs|rb|prisma|vue|svelte|astro|env|example|lock"
RUN = rf"\b(?:node|python3?|bash|sh|tsx|bun)\s+(?:-\S+\s+)*([\w./-]+\.(?:{KNOWN}))(?=\s|$)"
# Commands the package managers own, so they never appear in package.json scripts.
BUILT_IN = {
    "install", "i", "ci", "add", "remove", "update", "exec", "dlx", "create", "init", "publish", "run", "test",
    "start", "audit", "link", "login", "pack", "version", "why", "outdated", "store", "config", "x", "upgrade",
}


def instruction_files(repo):
    for root, dirs, names in os.walk(repo):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        for n in names:
            if n in ("CLAUDE.md", "AGENTS.md"):
                yield os.path.join(root, n)


def package_scripts(start, repo):
    """Scripts from the nearest package.json, walking up to the repo root."""
    here = start
    while True:
        p = os.path.join(here, "package.json")
        if os.path.isfile(p):
            try:
                with open(p, encoding="utf-8", errors="replace") as f:
                    return set(json.load(f).get("scripts") or {})
            except (ValueError, AttributeError, TypeError, RecursionError, OSError):
                return None
        if os.path.abspath(here) == os.path.abspath(repo):
            return None
        here = os.path.dirname(here)


def looks_like_path(s):
    if re.search(r"[\s*{}<>$|=,;()\[\]`\"']", s) or "://" in s or s.startswith(("@", "-", "~", "/", "#")):
        return False
    s = re.sub(r":\d+(-\d+)?$", "", s)
    if re.fullmatch(rf"\.(?!env)(?:{KNOWN})", s):  # a file type, such as .md
        return False
    return bool(re.search(rf"\.({KNOWN})$", s)) or (s.endswith("/") and len(s) > 1)


def missing_in_folder(s, folder, repo):
    """A path with no extension, such as src/billing, whose first folder does exist."""
    if "/" not in s or not re.fullmatch(r"[\w.-]+(/[\w.-]+)+", s) or "." in s.split("/")[-1]:
        return False
    return any(os.path.isdir(os.path.join(b, s.split("/")[0])) for b in (folder, repo)) and not any(
        os.path.exists(os.path.join(b, s)) for b in (folder, repo))


def exists(s, folder, repo, ignored):
    s = re.sub(r"(:\d+(-\d+)?|#.*)$", "", s)
    if any(os.path.exists(os.path.join(base, s)) for base in (folder, repo)):
        return True
    # Files kept out of git on purpose, such as .env.local, may be missing here.
    if s.rstrip("/").split("/")[-1].startswith(".env") or s.rstrip("/") in ignored:
        return True
    # A bare file name can be anywhere in the repo.
    if "/" not in s.rstrip("/"):
        for root, dirs, names in os.walk(repo):
            dirs[:] = [d for d in dirs if d not in SKIP]
            if s in names or s.rstrip("/") in dirs:
                return True
    return False


def check(path, repo):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    folder, problems, notes = os.path.dirname(path), [], []
    ignored = set()
    gi = os.path.join(repo, ".gitignore")
    if os.path.isfile(gi):
        with open(gi, encoding="utf-8", errors="replace") as f:
            ignored = {line.strip().strip("/") for line in f if line.strip() and not line.startswith("#")}
    lines = text.splitlines()
    if len(lines) > MAX_LINES:
        notes.append(f"{len(lines)} lines. Move detail into docs and link to it.")

    scripts = package_scripts(folder, repo)
    in_code, seen = False, set()
    for n, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        spans = [] if in_code else re.findall(r"`([^`]+)`", line)
        links = [] if in_code else re.findall(r"\]\(([^)\s]+)\)", line)
        for s in spans + links:
            if s not in seen and looks_like_path(s) and not exists(s, folder, repo, ignored):
                seen.add(s)
                problems.append(f"line {n}: {s} doesn't exist")
            elif s not in seen and missing_in_folder(s, folder, repo):
                seen.add(s)
                problems.append(f"line {n}: {s} doesn't exist")
        for code in [line.split(" #")[0]] if in_code else spans:
            for m in re.finditer(r"\b(npm run|pnpm run|yarn run|bun run|pnpm|yarn)\s+([\w:.-]+)", code):
                tool, name = m.groups()
                direct = tool in ("pnpm", "yarn")
                if scripts is None or name in scripts or name.startswith("-") or (direct and name in BUILT_IN):
                    continue
                if m.group() not in seen:
                    seen.add(m.group())
                    problems.append(f'line {n}: no "{name}" script in package.json')
            for m in re.finditer(r"\b(?:npm|pnpm|yarn|bun)\s+(start|test)\b", code):
                if scripts is not None and m[1] not in scripts and m.group() not in seen and not m.group().startswith("bun"):
                    seen.add(m.group())
                    problems.append(f'line {n}: no "{m[1]}" script in package.json')
            for s in re.findall(RUN, code):
                if s not in seen and looks_like_path(s) and not exists(s, folder, repo, ignored):
                    seen.add(s)
                    problems.append(f"line {n}: {s} doesn't exist")
            for s in code.split()[1:] if in_code else []:
                if "/" in s and s not in seen and looks_like_path(s) and not exists(s, folder, repo, ignored):
                    seen.add(s)
                    notes.append(f"line {n}: {s} isn't there. Fine if the command creates it.")
        if not in_code and re.search(r"(?<!\!)\[[A-Za-z][^\]\[]*\](?![\[(:])", re.sub(r"`[^`]*`|- \[[ xX]\]", "", line)):
            if re.search(r"^\s*(#|-|\||\[)|^\s*[A-Z][\w ]{0,30}: \[", line):
                problems.append(f"line {n}: looks like leftover template text: {line.strip()[:70]}")
        if in_code:
            if re.match(r"\s*\[[a-z][a-z ]*\](\s|$)", line):
                problems.append(f"line {n}: looks like leftover template text: {line.strip()[:70]}")
        if re.search(r"\b(TODO|TBD|FIXME)\b", line) and not in_code:
            notes.append(f"line {n}: unfinished: {line.strip()[:70]}")
    return problems, notes


def main():
    p = argparse.ArgumentParser(description="Find stale lines in CLAUDE.md and AGENTS.md.")
    p.add_argument("repo", nargs="?", default=".")
    a = p.parse_args()
    if not os.path.isdir(a.repo):
        sys.exit(f"{a.repo} is not a folder")
    found = list(instruction_files(a.repo))
    if not found:
        sys.exit("No CLAUDE.md or AGENTS.md here.")
    bad = 0
    for path in found:
        problems, notes = check(path, a.repo)
        bad += len(problems)
        print(f"{os.path.relpath(path, a.repo)}: " + ("looks current" if not problems + notes else ""))
        for x in problems:
            print(f"  FIX   {x}")
        for x in notes:
            print(f"  LOOK  {x}")
    print(f"\n{bad} to fix. This checks names only, so read the rules yourself to see if they're still true.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
