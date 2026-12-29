#!/usr/bin/env python3
"""Check and rank AI opportunities. Standard library only.

  assess.py opportunities.json
  assess.py opportunities.json --md assessment-tables.md

Works out hours saved a month as a range, after checking time. Exits 1 if a
number has no source or a needed answer is missing.
"""
import argparse
import json
import sys

APPROACHES = {"stop": "Stop doing it", "process": "Change the process", "rules": "Ordinary software",
              "buy": "Buy a product", "ai": "Use AI"}
MARK = "<!-- Written by assess.py. Changes here are lost when it runs again. -->"
READY = ["data_available", "allowed", "checkable", "mistakes_caught", "owner"]
NUMBERS = ["volume_per_month", "minutes_each", "share_handled", "check_minutes_each"]
BASES = ("measured", "said", "guess")
TEXT = ["name", "work_today", "pain", "why_this_approach", "if_wrong"]


def uses_ai(o):
    return o["approach"] == "ai" or o.get("uses_ai") is True


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def filled(v):
    return isinstance(v, str) and bool(v.strip())


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("opportunities"), list) or not data["opportunities"]:
        return ['the file needs an "opportunities" list with at least one entry']
    bad, seen = [], set()
    for n, o in enumerate(data["opportunities"], 1):
        if not isinstance(o, dict):
            bad.append(f"#{n}: should be an object")
            continue
        label = o.get("id") if filled(o.get("id")) else f"#{n}"
        if not filled(o.get("id")):
            bad.append(f"{label}: no id")
        elif label in seen:
            bad.append(f"{label}: id used twice")
        seen.add(label)
        bad += [f"{label}: {f} is empty" for f in TEXT if not filled(o.get(f))]
        if not isinstance(o.get("evidence"), list) or not o["evidence"] or not all(filled(e) for e in o["evidence"]):
            bad.append(f"{label}: evidence needs at least one line saying who said it or where it's from")
        approach = o.get("approach")
        if not filled(approach) or approach not in APPROACHES:
            bad.append(f"{label}: approach should be one of {', '.join(APPROACHES)}")
        if o.get("effort") not in ("days", "weeks", "months"):
            bad.append(f"{label}: effort should be days, weeks or months")
        if o.get("uses_ai") not in (None, True, False):
            bad.append(f"{label}: uses_ai should be true or false")
        if approach == "ai" or o.get("uses_ai") is True:
            ready = o.get("ready") if isinstance(o.get("ready"), dict) else {}
            for q in READY:
                if ready.get(q) not in ("yes", "no", "unknown"):
                    bad.append(f"{label}: ready.{q} should be yes, no or unknown")
            if any(ready.get(q) in ("no", "unknown") for q in READY) and not filled(o.get("ready_notes")):
                bad.append(f"{label}: explain the answers that aren't yes in ready_notes")
            if not filled(o.get("first_test")) and "no" not in [ready.get(q) for q in READY]:
                bad.append(f"{label}: first_test is empty")
        other = o.get("other_view")
        if other is not None and (not isinstance(other, dict) or not other or set(other) - set(NUMBERS)):
            bad.append(f"{label}: other_view should hold one or more of {', '.join(NUMBERS)}")
            other = None
        for f, v in [(f, o.get(f)) for f in NUMBERS] + list((other or {}).items()):
            if v is None:
                continue
            if not isinstance(v, dict) or not is_number(v.get("low")) or not is_number(v.get("high")):
                bad.append(f"{label}: {f} needs a low and a high number")
                continue
            if v["low"] < 0 or v["low"] > v["high"]:
                bad.append(f"{label}: {f} low should be 0 or more, and not above high")
            if f == "share_handled" and v["high"] > 1:
                bad.append(f"{label}: share_handled goes from 0 to 1")
            if v.get("basis") not in BASES:
                bad.append(f"{label}: {f} basis should be measured, said or guess")
            elif v["basis"] == "guess" and v["low"] == v["high"] and v["high"] not in (0, 1):
                bad.append(f"{label}: {f} is a guess, so give a range")
            if not filled(v.get("source")):
                bad.append(f"{label}: {f} has no source")
    return bad


def hours(o):
    if any(o.get(f) is None for f in NUMBERS):
        return None
    vol, mins, share, chk = (o[f] for f in NUMBERS)
    low = min(v * (mins["low"] * share["low"] - chk["high"]) for v in (vol["low"], vol["high"])) / 60
    high = max(v * (mins["high"] * share["high"] - chk["low"]) for v in (vol["low"], vol["high"])) / 60
    return low, high


def group(o):
    if not uses_ai(o):
        return "simple"
    answers = [o["ready"][q] for q in READY]
    if "no" in answers:
        return "not_now"
    if "unknown" in answers:
        return "find_out"
    return "ready"


HEADINGS = [
    ("ready", "Ready to pilot with AI"),
    ("find_out", "Could work with AI, find out first"),
    ("simple", "Better without AI"),
    ("not_now", "Not now"),
]


def span(h):
    return f"{h[0]:,.0f} to {h[1]:,.0f}" if h else "can't size yet"


def weak(o):
    named = {"volume_per_month": "volume", "minutes_each": "time each", "share_handled": "share handled",
             "check_minutes_each": "checking time"}
    missing = [named[f] for f in NUMBERS if o.get(f) is None]
    if missing:
        return "missing: " + ", ".join(missing)
    soft = [f"{named[f]} ({o[f]['basis']})" for f in NUMBERS if o[f]["basis"] != "measured"]
    return ", ".join(soft) or "all measured"


def report(data):
    cell = lambda s: str(s).replace("|", "\\|").replace("\n", " ")
    items = sorted(data["opportunities"], key=lambda o: (hours(o) is None, -(hours(o) or (0, 0))[0], o["id"]))
    out = ["## All opportunities", "", "Hours are per month, after the time people spend checking.", ""]
    for key, title in HEADINGS:
        rows = [o for o in items if group(o) == key]
        if not rows:
            continue
        out += [f"### {title}", "", "| | Opportunity | Fix | Hours saved | Not measured yet | Effort |", "|---|---|---|---|---|---|"]
        for o in rows:
            out.append("| " + " | ".join(cell(x) for x in (
                o["id"], o["name"], APPROACHES[o["approach"]] + (" that uses AI" if o.get("uses_ai") and o["approach"] == "buy" else ""), span(hours(o)), weak(o), o["effort"])) + " |")
        out.append("")
        for o in rows:
            line = f"- {o['id']}: {o['why_this_approach']}. If it's wrong: {o['if_wrong']}."
            if uses_ai(o):
                open_q = [f"{q.replace('_', ' ')} ({o['ready'][q]})" for q in READY if o["ready"][q] != "yes"]
                if open_q:
                    line += f" Not settled: {', '.join(open_q)}. {o['ready_notes']}."
                if filled(o.get("first_test")):
                    line += f" First test: {o['first_test']}."
            if filled(o.get("other_value")):
                line += f" Also: {o['other_value']}."
            h = hours(o)
            if o.get("other_view"):
                second = hours({**o, **o["other_view"]})
                who = "; ".join(f"{f.replace('_', ' ')} from {v['source']}" for f, v in o["other_view"].items())
                line += f" People disagree: with {who}, it's {span(second)} hours. Measure this first."
            if h and h[0] <= 0:
                line += " At the low estimate, it saves nothing."
            out.append(line.replace("..", ".").replace("?.", "?"))
        out.append("")
    out += ["### Where the numbers came from", ""]
    for o in items:
        for f, v in [(f, o.get(f)) for f in NUMBERS] + list((o.get("other_view") or {}).items()):
            if v:
                same = v["low"] == v["high"]
                out.append(f"- {o['id']} {f.replace('_', ' ')}: {v['low']:g}" + ("" if same else f" to {v['high']:g}")
                           + f", {v['basis']}, {v['source']}")
    return "\n".join(out) + "\n"


def main():
    p = argparse.ArgumentParser(description="Check and rank AI opportunities.")
    p.add_argument("file")
    p.add_argument("--md", help="write the tables here. Only replaces a file this script wrote.")
    a = p.parse_args()
    try:
        with open(a.file, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, UnicodeDecodeError) as e:
        sys.exit(f"Can't read {a.file}: {e}")
    except json.JSONDecodeError as e:
        sys.exit(f"{a.file} is not valid JSON: line {e.lineno}, {e.msg}")
    bad = check(data)
    if bad:
        sys.exit(f"{len(bad)} to fix:\n  " + "\n  ".join(bad))
    text = report(data)
    if a.md:
        try:
            with open(a.md, encoding="utf-8", errors="replace") as f:
                if not f.read(len(MARK)) == MARK:
                    sys.exit(f"{a.md} wasn't written by this script. Choose another name, so nothing is lost.")
        except FileNotFoundError:
            pass
        with open(a.md, "w", encoding="utf-8") as f:
            f.write(MARK + "\n\n" + text)
        print(f"Wrote {a.md}")
    else:
        print(text)


if __name__ == "__main__":
    main()
