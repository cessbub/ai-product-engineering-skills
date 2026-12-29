#!/usr/bin/env python3
"""Count feedback themes by person, and check every quote. Standard library only.

  count_themes.py feedback.jsonl feedback-tags.jsonl

Exits 1 if a quote isn't in the feedback, or an item was never labelled.
"""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict

HURT = {"blocked": 0, "slowed": 1, "annoyed": 2, "praise": 3}
PERSONAL = re.compile(r"[\w.+-]+@[\w-]+\.\w+|\+?\d[\d ()-]{8,}\d")


def read(path):
    rows = []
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
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"]:
            sys.exit(f'{path} line {n}: needs an "id" in text')
        for k in ("person", "source", "segment", "date", "text", "theme", "hurt", "quote"):
            if row.get(k) is not None and not isinstance(row[k], str):
                sys.exit(f"{path} line {n}: {k} should be text")
        row["line"] = n
        rows.append(row)
    if not rows:
        sys.exit(f"{path} is empty")
    return rows


def plain(text):
    text = text.lower().replace("\u2019", "'").replace("'", "")
    return " ".join(re.sub(r"[^\w]+", " ", text).split())


def quote_found(quote, text):
    padded, pos = f" {plain(text)} ", 0
    parts = [p for p in (plain(x) for x in re.split(r"\.{3,}|\u2026", quote)) if p]
    for p in parts:
        i = padded.find(f" {p} ", pos)
        if i < 0:
            return False
        pos = i + len(p) + 1
    return bool(parts)


def split(counter):
    return ", ".join(f"{k} {v}" for k, v in counter.most_common())


def main():
    p = argparse.ArgumentParser(description="Count feedback themes by person, and check every quote.")
    p.add_argument("feedback")
    p.add_argument("tags")
    a = p.parse_args()
    items, bad = {}, []
    for f in read(a.feedback):
        if f["id"] in items:
            bad.append(f"feedback line {f['line']}: id {f['id']} used twice")
        if not f.get("text") or not f.get("person") or not f.get("source"):
            bad.append(f"feedback line {f['line']}: {f['id']} needs a person, a source and text")
        items[f["id"]] = f
    seen, tags = set(), []
    for t in read(a.tags):
        where = f"tags line {t['line']} ({t['id']})"
        if t["id"] not in items:
            bad.append(f"{where}: no feedback with this id")
            continue
        seen.add(t["id"])
        if not t.get("theme"):
            continue
        if t.get("hurt") not in HURT:
            bad.append(f"{where}: hurt should be {', '.join(HURT)}")
        elif not t.get("quote") or not quote_found(t["quote"], items[t["id"]].get("text") or ""):
            bad.append(f'{where}: not in the feedback: "{t.get("quote") or ""}"')
        tags.append(t)
    unread = [i for i in items if i not in seen]
    if unread:
        bad.append(f"{len(unread)} items were never labelled: {', '.join(unread[:10])}")
    if bad:
        sys.exit(f"{len(bad)} to fix:\n  " + "\n  ".join(bad))

    people = {f["person"] for f in items.values()}
    print(f"{len(items)} pieces of feedback from {len(people)} people. Sources: {split(Counter(f['source'] for f in items.values()))}.")
    loud = [(k, v) for k, v in Counter(f["person"] for f in items.values()).most_common(3) if v >= 3]
    if loud:
        print("Wrote often, counted once per theme: " + ", ".join(f"{k} ({v} times)" for k, v in loud))
    texts = Counter(plain(f["text"]) for f in items.values())
    copies = sum(v - 1 for v in texts.values() if v > 1)
    if copies:
        print(f"{copies} items repeat another item word for word. Check for copies or fake reviews.")
    hidden = [i for i, f in items.items() if PERSONAL.search(f["text"])]
    if hidden:
        print("May contain an email or phone number, so clean before sharing: " + ", ".join(hidden[:10]))

    groups = defaultdict(list)
    for t in tags:
        groups[t["theme"].strip()].append(t)
    who = {k: {items[t["id"]]["person"] for t in v} for k, v in groups.items()}
    problems = [k for k in groups if any(t["hurt"] != "praise" for t in groups[k])]
    problems.sort(key=lambda k: (k.lower() == "other", -len(who[k]), k))
    print("\n| Theme | People | Mentions | Blocked | Slowed | Annoyed | Sources |\n|---|---|---|---|---|---|---|")
    for k in problems:
        worst = {}
        for t in groups[k]:
            person = items[t["id"]]["person"]
            worst[person] = min(worst.get(person, 3), HURT[t["hurt"]])
        level = Counter(worst.values())
        sources = Counter(s for _, s in {(items[t["id"]]["person"], items[t["id"]]["source"]) for t in groups[k]})
        print(f"| {k} | {len(who[k])} | {len(groups[k])} | {level[0]} | {level[1]} | {level[2]} | {split(sources)} |")
    liked = sorted((k for k in groups if k not in problems), key=lambda k: -len(who[k]))
    if liked:
        print("\nLiked: " + "; ".join(f"{k} ({len(who[k])} people)" for k in liked))

    if any(f.get("segment") for f in items.values()):
        total = Counter(s for _, s in {(f["person"], f.get("segment") or "unknown") for f in items.values()})
        print("\nBy kind of customer (people with the theme, of people in that group):")
        for k in problems:
            part = Counter(s for _, s in {(items[t["id"]]["person"], items[t["id"]].get("segment") or "unknown") for t in groups[k]})
            print(f"  {k}: " + ", ".join(f"{s} {part[s]} of {n}" for s, n in total.most_common()))
    months = sorted({f["date"][:7] for f in items.values() if f.get("date")})
    if len(months) > 1:
        print("\nBy month (people): ")
        for k in problems:
            by = Counter(m for _, m in {(items[t["id"]]["person"], (items[t["id"]].get("date") or "")[:7]) for t in groups[k]})
            print(f"  {k}: " + ", ".join(f"{m} {by[m]}" for m in months))

    thin = [k for k in problems if len(who[k]) == 1]
    single = [k for k in problems if len(who[k]) > 2 and len({items[t["id"]]["source"] for t in groups[k]}) == 1]
    if thin:
        print("\nFrom one person only: " + "; ".join(thin) + ". Still urgent if it's about safety, money or privacy.")
    if single:
        print("From one source only: " + "; ".join(single))
    other = next((k for k in groups if k.lower() == "other"), None)
    if other and len({t["id"] for t in groups[other]}) > len(items) / 5:
        print("More than a fifth of the feedback is \"other\". The themes don't fit yet.")
    if len(people) < 30:
        print(f"\nOnly {len(people)} people. Good for finding problems, too few to compare how common they are.")
    print("These are people who spoke up, not a share of all customers.")


if __name__ == "__main__":
    main()
