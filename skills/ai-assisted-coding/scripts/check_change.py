#!/usr/bin/env python3
"""Measure a change and point at things worth a second look. Standard library and git only.

  check_change.py                  uncommitted work
  check_change.py --base main      everything on this branch, uncommitted work included
  check_change.py --base main --repo path/to/repo

It only reads. Exits 0 with nothing to look at, 1 with something, 2 if it couldn't run.
"""
import argparse
import os
import re
import subprocess
import sys

LIMIT = 400
GENERATED = re.compile(r"(^|/)(package-lock\.json|yarn\.lock|pnpm-lock\.yaml|poetry\.lock|uv\.lock|Cargo\.lock|Gemfile\.lock|composer\.lock|go\.sum)$"
                       r"|\.(snap|min\.js|min\.css|map|svg)$|(^|/)(dist|build|vendor|node_modules|__snapshots__)/")
CODE = re.compile(r"\.(py|js|jsx|ts|tsx|mjs|cjs|go|rs|rb|java|kt|swift|php|cs|c|cc|cpp|h|sql|sh|vue|svelte|dart|scala)$")
TEST = re.compile(r"(^|/)(tests?|__tests__|specs?|e2e)/|(^|/)test_[^/]+$|[._-](test|spec|tests)\.[^/]+$|(Test|Tests|Spec)\.[a-z]+$")
PACKAGES = re.compile(r"(^|/)(package\.json|requirements[^/]*\.txt|pyproject\.toml|Cargo\.toml|go\.mod|Gemfile|composer\.json|Podfile|pubspec\.yaml)$")
CHECKS = re.compile(r"\bassert\w*\b|\bexpect\s*\(|\.should\b|\bXCTAssert\w*|\brequire\.\w+\(t\b")
SKIPS = re.compile(r"\b(it|test|describe|context|suite)\.(skip(If)?|only|todo|runIf|fixme|failing)\b|\b(xit|xdescribe|xtest|fit|fdescribe)\s*\(|@(pytest\.mark\.)?(skip(if)?|xfail|unittest\.skip(If|Unless)?|Disabled|Ignore)\b"
                   r"|@unittest\.skip|\bpytest\.skip\(|\bself\.skipTest\(|\bt\.Skip\(|\bXCTSkip\b")
SILENCED = re.compile(r"@ts-(ignore|nocheck|expect-error)|eslint-disable|#\s*noqa|#\s*type:\s*ignore|\bas any\b|swiftlint:disable|#\[allow\(|//\s*nolint|--no-verify")
SWALLOWED = re.compile(r"\bexcept\b[^\n:]*:\s*(pass|\.\.\.|continue)\b|\bexcept\b[^\n:]*:\s*\.\.\.|catch\s*(\([^)]*\))?\s*\{\s*\}|\.catch\(\s*\(\s*\w*\s*\)\s*=>\s*(\{\s*\}|null|undefined)\s*\)")
LEFTOVER = re.compile(r"\b(TODO|FIXME|HACK|XXX)\b|\bnot implemented\b|\bNotImplementedError\b|\bdebugger;|\bbreakpoint\(\)", re.I)


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, "-c", "core.quotepath=off", *args], capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode("utf-8", "replace").strip().split("\n")[0] or "git failed")
    return r.stdout.decode("utf-8", "replace")


def changes(repo, base):
    """{path: {"added": [(line, text)], "removed": [text], "gone": bool}}, read hunk by hunk."""
    start = git(repo, "merge-base", base, "HEAD").strip() if base else "HEAD"
    text = git(repo, "diff", "--no-ext-diff", "--no-color", "--no-renames", "--src-prefix=a/", "--dst-prefix=b/", "--unified=0", start)
    files, now, old, new, number = {}, None, 0, 0, 0
    for line in text.split("\n"):
        if old > 0 and line.startswith("-"):
            old -= 1
            now["removed"].append(line[1:])
        elif new > 0 and line.startswith("+"):
            new -= 1
            now["added"].append((number, line[1:]))
            number += 1
        elif line.startswith("diff --git "):
            path = line[len("diff --git "):]
            path = path[2:(len(path) - 1) // 2] if " b/" in path else path
            now = files.setdefault(path, {"added": [], "removed": [], "gone": False})
        elif line.startswith("deleted file"):
            now["gone"] = True
        else:
            m = re.match(r"@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", line)
            if m:
                old, new, number = int(m[1] or 1), int(m[3] or 1), int(m[2])
    for path in git(repo, "ls-files", "--others", "--exclude-standard", "-z").split("\0"):
        full = os.path.join(repo, path)
        if not path or not os.path.isfile(full) or os.path.islink(full):
            continue
        with open(full, "rb") as f:
            data = f.read(2_000_000)
        lines = [] if b"\0" in data else data.decode("utf-8", "replace").splitlines()
        files[path] = {"added": list(enumerate(lines, 1)), "removed": [], "gone": False}
    return files


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--base", help="the branch it will be merged into, such as main")
    p.add_argument("--repo", default=".")
    a = p.parse_args()
    if a.base and a.base.startswith("-"):
        p.error("--base should be a branch name")
    try:
        repo = git(a.repo, "rev-parse", "--show-toplevel").strip()
        files = changes(repo, a.base)
    except (RuntimeError, OSError) as e:
        print(f"Can't read the change: {e}", file=sys.stderr)
        return 2
    if not files:
        print("Nothing has changed.")
        return 0
    size = lambda f: len(f["added"]) + len(f["removed"])
    counted = {k: v for k, v in files.items() if not GENERATED.search(k)}
    code = {k: v for k, v in counted.items() if CODE.search(k) and not TEST.search(k)}
    tests = {k: v for k, v in counted.items() if CODE.search(k) and TEST.search(k)}
    total = sum(map(size, counted.values()))
    print(f"{len(files)} files, {total} lines changed: {sum(map(size, code.values()))} in code, {sum(map(size, tests.values()))} in tests."
          + (f" {len(files) - len(counted)} generated files not counted." if len(files) > len(counted) else "") + "\n")
    first, look = [], []
    for path, f in sorted(tests.items()):
        if f["gone"]:
            first.append(f"{path}  a test file was deleted")
            continue
        for n, line in f["added"]:
            if SKIPS.search(line):
                first.append(f"{path}:{n}  a test was switched off, or others were by using only: {line.strip()[:80]}")
        before, after = (sum(len(CHECKS.findall(x)) for x in group) for group in (f["removed"], [x for _, x in f["added"]]))
        if before > after:
            first.append(f"{path}  has fewer checks than before ({before} removed, {after} added)")
        # The same check with another expected value: a real change of plan, or a test bent to fit the code.
        shape = lambda x: re.sub(r"\d[\d_.]*|\"[^\"]*\"|'[^']*'|\b(True|False|None|true|false|null)\b", "#", re.sub(r"\.(not\.)?(to|should)[A-Z]\w*\(.*$", ".to#", " ".join(x.split())))
        # An expected value can also stand alone on the next line, as in "== 40".
        checks = lambda x: CHECKS.search(x) or re.match(r"\s*(==|!=|<=?|>=?|is)\s", x)
        old = {}
        for x in f["removed"]:
            if checks(x):
                old.setdefault(shape(x), []).append(" ".join(x.split()))
        for n, line in f["added"]:
            was = old.get(shape(line), [])
            if checks(line) and was and " ".join(line.split()) not in was:
                first.append(f"{path}:{n}  what a test expects was changed: {was.pop(0)[:60]}  ->  {line.strip()[:60]}")
    for path, f in sorted(counted.items()):
        if re.search(r"(^|/)\.env(\.(?!example|sample|template)[\w.]+)?$", path) and not f["gone"]:
            first.append(f"{path}  a settings file that may hold secrets")
        if not CODE.search(path):
            continue
        for n, line in f["added"]:
            for what, rule in (("a warning was silenced", SILENCED), ("an error is caught and ignored", SWALLOWED), ("unfinished or left over", LEFTOVER)):
                if rule.search(line):
                    look.append(f"{path}:{n}  {what}: {line.strip()[:80]}")
        joined = "\n".join(x for _, x in f["added"])
        if re.search(r"except[^\n]*:\s*\n\s*(pass\b|\.\.\.|continue\b)|catch\s*(\([^)]*\))?\s*\{\s*\n\s*\}", joined):
            look.append(f"{path}  an error is caught and ignored")
    for path, f in sorted(counted.items()):
        if PACKAGES.search(path) and f["added"]:
            look.append(f"{path}  changed. Check that each new package is real, needed and spelled right.")
    changed_code = sum(len(v["added"]) for v in code.values())
    if changed_code > 10 and not any(v["added"] for v in tests.values()):
        look.append("Code changed and no test did.")
    if total > LIMIT:
        look.append(f"{total} lines is a lot to review well. Look for a place to split it.")
    for item in first:
        print(f"FIRST  {item}")
    for item in look:
        print(f"LOOK   {item}")
    if first or look:
        print(f"\n{len(first)} to look at first, {len(look)} more. Each can be fine. Ask why it's there.")
        return 1
    print("Nothing stands out. This doesn't read the code, so you still have to.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
