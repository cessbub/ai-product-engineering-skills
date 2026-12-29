#!/usr/bin/env python3
"""Check an implementation audit against the spec and the code, then write it up.
Standard library only.

  check_audit.py audit.json --repo path/to/repo
  check_audit.py audit.json --repo path/to/repo --md audit.md

Exits 1 and writes nothing if a quote, a line of code or a proof doesn't hold.
"""
import argparse
import json
import os
import re
import sys

MARK = "<!-- Written by check_audit.py. Changes here are lost when it runs again. -->"

STATUSES = {
    "missing": "Missing", "different": "Different from what was asked", "partly": "Partly done",
    "unclear": "Needs a decision", "unproven": "Looks right, not proven", "met": "Met",
}
GAPS = ("missing", "different", "partly")
NEAR = 3
TESTY = re.compile(r"(^|[/._-])(tests?|specs?|__tests__|e2e)([/._-]|$)|[a-z](Tests?|Specs?)\.")
# Lines in a spec that usually hold a requirement.
SIGNS = re.compile(r"\b(must|shall|should|can|cannot|can't|may not|never|always|only|at least|at most|up to|no more than|within|needs? to|has to|have to)\b", re.I)


def plain(text):
    text = text.lower().replace("\u2019", "'").replace("'", "")
    return " ".join(re.sub(r"[^\w]+", " ", text).split())


def quote_found(quote, text):
    padded, pos = f" {text} ", 0
    parts = [p for p in (plain(x) for x in re.split(r"\.{3,}|\u2026", quote)) if p]
    for p in parts:
        i = padded.find(f" {p} ", pos)
        if i < 0:
            return False
        pos = i + len(p) + 1
    return bool(parts)


def filled(v):
    return isinstance(v, str) and bool(v.strip())


def read_text(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return None


class Files:
    """Reads each file once. Looks in the repo first, then in the current folder."""

    def __init__(self, repo):
        self.repo, self.seen = repo, {}

    def get(self, name, repo_only=False):
        if (name, repo_only) not in self.seen:
            text = read_text(os.path.join(self.repo, name))
            if text is None and not repo_only:
                text = read_text(name)
            self.seen[name, repo_only] = text
        return self.seen[name, repo_only]

    def find(self, name):
        """What's in a file, None if it isn't there. A bare name can be anywhere in the repo."""
        text = self.get(name, repo_only=True)
        if text is None and "/" not in name:
            for root, dirs, names in os.walk(self.repo):
                dirs[:] = [d for d in dirs if d not in (".git", "node_modules")]
                if name in names:
                    text = read_text(os.path.join(root, name))
                    break
        return text if text is None else text.strip()


def check_evidence(item, label, files):
    bad, evidence = [], item.get("evidence")
    if evidence is None:
        return bad
    if not isinstance(evidence, list) or not all(isinstance(e, dict) for e in evidence):
        return [f"{label}: evidence should be a list of objects"]
    for e in evidence:
        name, line, code = e.get("file"), e.get("line"), e.get("code")
        if not filled(name) or not filled(code) or not isinstance(line, int) or isinstance(line, bool):
            bad.append(f"{label}: evidence needs a file, a line number and the code")
            continue
        text = files.get(name, repo_only=True)
        if text is None:
            bad.append(f"{label}: can't read {name}")
            continue
        if len(re.findall(r"\w+", code)) < 2:
            bad.append(f"{label}: `{code.strip()[:20]}` is too little code to prove anything. Quote the line that does it.")
            continue
        lines = text.split("\n")
        height = code.strip().count("\n") + 1
        window = "".join("\n".join(lines[max(0, line - 1 - NEAR):line - 1 + height + NEAR]).split())
        if "".join(code.split()) not in window:
            bad.append(f"{label}: {name} line {line} doesn't have: {code.strip()[:70]}")
    return bad


def check(data, files):
    if not isinstance(data, dict) or not isinstance(data.get("requirements"), list) or not data["requirements"]:
        return ['the file needs a "requirements" list with at least one entry']
    bad, seen = [], set()
    sources = data.get("sources")
    if not isinstance(sources, list) or not sources or not all(filled(s) for s in sources):
        return ["sources should list the files the requirements came from"]
    for s in sources:
        if files.get(s) is None:
            bad.append(f"can't read the source {s}")
    for n, r in enumerate(data["requirements"], 1):
        if not isinstance(r, dict):
            bad.append(f"requirement #{n} should be an object")
            continue
        label = r["id"] if filled(r.get("id")) else f"requirement #{n}"
        if not filled(r.get("id")):
            bad.append(f"{label}: no id")
        elif label in seen:
            bad.append(f"{label}: id used twice")
        seen.add(label)
        status = r.get("status")
        if not isinstance(status, str) or status not in STATUSES:
            bad.append(f"{label}: status should be one of {', '.join(STATUSES)}")
            continue
        if r.get("source") not in sources:
            bad.append(f"{label}: source isn't in the sources list")
        elif not filled(r.get("text")):
            bad.append(f"{label}: text is empty")
        elif files.get(r["source"]) is not None and not quote_found(r["text"], plain(files.get(r["source"]))):
            bad.append(f'{label}: not in {r["source"]}: "{r["text"]}"')
        bad += check_evidence(r, label, files)
        if status in ("met", "partly", "different", "unproven") and not r.get("evidence"):
            bad.append(f"{label}: {status} needs evidence")
        proof = r.get("proof")
        if proof is not None and not (isinstance(proof, dict) and proof.get("how") in ("ran", "test", "read")
                                      and filled(proof.get("what"))):
            bad.append(f"{label}: proof needs how (ran, test or read) and what")
        elif status == "met" and (not proof or proof["how"] == "read"):
            bad.append(f"{label}: met needs a proof from something you ran, a test included. Otherwise use unproven.")
        elif proof and proof["how"] == "test":
            words = re.findall(r"[\w./-]+\.[A-Za-z]{1,6}\b", re.sub(r"\w+://\S+", " ", proof["what"]))
            named = [w for w in words if TESTY.search(w)]
            found = {w: files.find(w) for w in named}
            if not named:
                bad.append(f"{label}: name the test file in the proof")
            elif not any(found.values()):
                empty = [w for w in named if found[w] == ""]
                bad.append(f"{label}: the proof names {(empty or named)[0]}, which " + ("is empty" if empty else "isn't there"))
        searched = r.get("searched")
        if searched is not None and not (isinstance(searched, list) and all(filled(s) for s in searched)):
            bad.append(f"{label}: searched should be a list of words")
        elif status == "missing" and not searched:
            bad.append(f"{label}: missing needs the words you searched for")
        needed = ["gap"] if status != "met" else []
        needed += ["user_effect", "fix"] if status in GAPS else []
        bad += [f"{label}: {f} is empty" for f in needed if not filled(r.get(f))]
    extras = data.get("extras")
    if extras is not None and not isinstance(extras, list):
        bad.append("extras should be a list")
    for n, x in enumerate(extras if isinstance(extras, list) else [], 1):
        label = f"extra #{n}"
        if not isinstance(x, dict) or not filled(x.get("what")) or not filled(x.get("question")):
            bad.append(f"{label}: needs what and a question")
            continue
        if not x.get("evidence"):
            bad.append(f"{label}: needs evidence")
        bad += check_evidence(x, label, files)
    skipped = data.get("not_checked")
    if skipped is not None and not (isinstance(skipped, list) and all(filled(s) for s in skipped)):
        bad.append("not_checked should be a list of text")
    return bad


def uncovered(data, files):
    """Lines that read like a requirement and that no entry quotes."""
    out = []
    for s in data["sources"]:
        quotes = [plain(part) for r in data["requirements"] if r["source"] == s
                  for part in re.split(r"\.{3,}|\u2026", r["text"])]
        in_code = False
        for n, line in enumerate(files.get(s).split("\n"), 1):
            if line.lstrip().startswith("```"):
                in_code = not in_code
            if in_code or line.lstrip().startswith("#"):
                continue
            for sentence in re.split(r"(?<=[.!?])\s+", line):
                text = plain(sentence)
                if len(text.split()) < 4 or not SIGNS.search(sentence):
                    continue
                if not any(q and (q in text or text in q) for q in quotes):
                    out.append(f"{s} line {n}: {sentence.strip()[:110]}")
    return out


def markdown(d, extra_lines):
    out = [f"# {d.get('project') or 'Implementation'} audit", ""]
    counts = {s: [r for r in d["requirements"] if r["status"] == s] for s in STATUSES}
    out.append(f"{len(counts['met'])} of {len(d['requirements'])} requirements are met. Checked against: {', '.join(d['sources'])}.")
    out += ["", "| Status | Count | Which |", "|---|---|---|"]
    out += [f"| {name} | {len(counts[s])} | {', '.join(r['id'] for r in counts[s])} |" for s, name in STATUSES.items() if counts[s]]
    where = lambda x: [f"- Code: `{e['file']}` line {e['line']}: `{' '.join(e['code'].split())}`" for e in x.get("evidence") or []]
    how = {"ran": "Ran it", "test": "Test", "read": "Read only"}
    for s, name in STATUSES.items():
        if not counts[s]:
            continue
        out += ["", f"## {name}"]
        for r in counts[s]:
            out += ["", f"### {r['id']}. {r['text']}", ""]
            for field, label in (("gap", "Gap"), ("user_effect", "What users see"), ("fix", "Smallest fix")):
                if filled(r.get(field)):
                    out.append(f"- {label}: {r[field]}")
            if r.get("proof"):
                out.append(f"- {how[r['proof']['how']]}: {r['proof']['what']}")
            if r.get("searched"):
                out.append(f"- Searched for: {', '.join(r['searched'])}")
            out += where(r)
    if d.get("extras"):
        out += ["", "## Built without being asked for"]
        for x in d["extras"]:
            out += ["", f"- {x['what']}. {x['question']}"] + ["  " + line for line in where(x)]
    if d.get("not_checked"):
        out += ["", "## Not checked", ""] + [f"- {x}" for x in d["not_checked"]]
    if extra_lines:
        out += ["", "## Lines in the source with no entry", ""] + [f"- {x}" for x in extra_lines]
    return "\n".join(out) + "\n"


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
    p = argparse.ArgumentParser(description="Check an implementation audit against the spec and the code.")
    p.add_argument("audit")
    p.add_argument("--repo", default=".", help="folder the code is in")
    p.add_argument("--md", help="write a readable version here")
    a = p.parse_args()
    if not os.path.isdir(a.repo):
        sys.exit(f"{a.repo} is not a folder")
    try:
        with open(a.audit, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, UnicodeDecodeError) as e:
        sys.exit(f"Can't read {a.audit}: {e}")
    except json.JSONDecodeError as e:
        sys.exit(f"{a.audit} is not valid JSON: line {e.lineno}, {e.msg}")
    files = Files(a.repo)
    bad = check(data, files)
    if bad:
        sys.exit(f"{len(bad)} to fix:\n  " + "\n  ".join(bad))
    left = uncovered(data, files)
    if a.md:
        save(a.md, markdown(data, left))
    met = sum(r["status"] == "met" for r in data["requirements"])
    print(f"The quotes and code are where they should be, and each proof is written down. This can't tell if a proof is true. {met} of {len(data['requirements'])} requirements met.")
    if left:
        print("These lines look like requirements and have no entry. Add them, or be sure they aren't:\n  " + "\n  ".join(left))


if __name__ == "__main__":
    main()
