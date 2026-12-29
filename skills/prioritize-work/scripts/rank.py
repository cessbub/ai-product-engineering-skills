#!/usr/bin/env python3
"""Score a backlog with RICE as ranges, place it on a matrix, and check MoSCoW. Standard library only.

  rank.py items.json
  rank.py items.json --md ranking.md

Exits 1 if a number has no source, or the plan can't work as written.
"""
import argparse
import json
import statistics
import sys

MARK = "<!-- Written by rank.py. Changes here are lost when it runs again. -->"
IMPACT = (3, 2, 1, 0.5, 0.25)
NAMES = {"must": "Must", "should": "Should", "could": "Could", "wont": "Won't, this time"}
GROUPS = tuple(NAMES)
ROOM = 0.6
PLACES = {(True, False): "Do first", (True, True): "Plan it", (False, False): "Fill a gap", (False, True): "Leave it"}


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and abs(v) < 1e15


def filled(v):
    return isinstance(v, str) and bool(v.strip())


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("items"), list) or not data["items"]:
        return ['the file needs an "items" list with at least one entry']
    bad, seen = [], set()
    for f in ("goal", "reach_period"):
        if not filled(data.get(f)):
            bad.append(f"{f} is empty")
    capacity = data.get("capacity_weeks")
    if capacity is not None and (not is_number(capacity) or capacity <= 0):
        bad.append("capacity_weeks should be a number above 0")
    for n, o in enumerate(data["items"], 1):
        if not isinstance(o, dict):
            bad.append(f"#{n}: should be an object")
            continue
        label = o["id"] if filled(o.get("id")) else f"#{n}"
        if not filled(o.get("id")):
            bad.append(f"{label}: no id")
        elif label in seen:
            bad.append(f"{label}: id used twice")
        seen.add(label)
        bad += [f"{label}: {f} is empty" for f in ("name", "impact_why", "confidence_why") if not filled(o.get(f))]
        for f in ("reach", "effort_weeks"):
            v = o.get(f)
            if not isinstance(v, dict) or not is_number(v.get("low")) or not is_number(v.get("high")):
                bad.append(f"{label}: {f} needs a low and a high number")
                continue
            if v["low"] > v["high"] or v["low"] < 0 or (f == "effort_weeks" and v["low"] == 0):
                bad.append(f"{label}: {f} low should be {'above 0' if f == 'effort_weeks' else '0 or more'}, and not above high")
            if not filled(v.get("source")):
                bad.append(f"{label}: {f} has no source")
        if not is_number(o.get("impact")) or o["impact"] not in IMPACT:
            bad.append(f"{label}: impact should be one of {', '.join(map(str, IMPACT))}")
        if not is_number(o.get("confidence")) or not 0 <= o["confidence"] <= 100:
            bad.append(f"{label}: confidence goes from 50 to 100")
        elif o["confidence"] < 50:
            bad.append(f"{label}: confidence is under 50, so find out more before scoring it")
        if o.get("moscow") is not None and o["moscow"] not in GROUPS:
            bad.append(f"{label}: moscow should be one of {', '.join(GROUPS)}")
        needs = o.get("needs")
        if needs is not None and (not isinstance(needs, list) or not all(filled(x) for x in needs)):
            bad.append(f"{label}: needs should be a list of ids")
    if not bad:
        grouped = [o["id"] for o in data["items"] if o.get("moscow")]
        if grouped and len(grouped) < len(data["items"]):
            bad.append("some items have a moscow group and some don't")
        for o in data["items"]:
            bad += [f"{o['id']}: needs {x}, which isn't in the list" for x in o.get("needs") or [] if x not in seen]
            if o["id"] in (o.get("needs") or []):
                bad.append(f"{o['id']}: needs itself")
    if not bad:
        left = {o["id"]: set(o.get("needs") or []) for o in data["items"]}
        while True:
            ready = {i for i, needs in left.items() if not needs & left.keys()}
            if not ready:
                break
            left = {i: needs for i, needs in left.items() if i not in ready}
        if left:
            bad.append(f"{', '.join(sorted(left))}: these wait for each other in a circle")
    return bad


def score(o):
    share = o["impact"] * o["confidence"] / 100
    reach, effort = o["reach"], o["effort_weeks"]
    middle = lambda v: (v["low"] + v["high"]) / 2
    return {**o, "low": reach["low"] * share / effort["high"], "high": reach["high"] * share / effort["low"],
            "mid": middle(reach) * share / middle(effort), "value": middle(reach) * share, "weeks": middle(effort)}


def num(v):
    return f"{v:,.0f}" if v >= 10 else f"{v:.1f}"


def cell(v):
    return v.replace("|", "/").replace("\n", " ")


def build(data):
    items = sorted((score(o) for o in data["items"]), key=lambda o: (-o["mid"], o["id"]))
    value, weeks = (statistics.median(o[k] for o in items) for k in ("value", "weeks"))
    place = {o["id"]: PLACES[(o["value"] >= value, o["weeks"] > weeks)] for o in items}
    rank = {o["id"]: n for n, o in enumerate(items)}
    out = [f"Goal: {data['goal']}. Reach is counted over {data['reach_period']}.", "",
           "| Order | Item | Score | Range | Weeks | Matrix |", "|---|---|---|---|---|---|"]
    for n, o in enumerate(items, 1):
        e = o["effort_weeks"]
        out.append(f"| {n} | {o['id']}. {cell(o['name'])} | {num(o['mid'])} | {num(o['low'])} to {num(o['high'])} | {e['low']:g} to {e['high']:g} | {place[o['id']]} |")
    notes, fixes = [], []
    for n, a in enumerate(items):
        close = [b["id"] for b in items[n + 1:] if b["high"] >= a["low"]]
        if close:
            many = f"{', '.join(close[:-1])} or {close[-1]}" if len(close) > 1 else close[0]
            notes.append(f"{a['id']} is too close to call with {many}. Choose with judgment.")
    if len(items) < 4:
        notes.append("With fewer than four items the matrix says little, because it only compares them with each other.")
    group = {o["id"]: o.get("moscow") for o in items}
    for o in items:
        for x in o.get("needs") or []:
            if rank[x] > rank[o["id"]]:
                notes.append(f"{o['id']} needs {x}, so {x} goes first even though it scores lower.")
            if group[o["id"]] == "must" and group[x] != "must":
                fixes.append(f"{o['id']} is a must and needs {x}, which isn't one.")
    if any(group.values()):
        out += ["", "| Group | Items | Weeks |", "|---|---|---|"]
        total = {}
        for g in GROUPS:
            mine = [o for o in items if o["moscow"] == g]
            low, high = (sum(o["effort_weeks"][k] for o in mine) for k in ("low", "high"))
            total[g] = (low, high)
            out.append(f"| {NAMES[g]} | {', '.join(o['id'] for o in mine) or 'none'} | {low:g} to {high:g} |")
        capacity = data.get("capacity_weeks")
        if capacity:
            low, high = total["must"]
            if low > capacity:
                fixes.append(f"The musts need at least {low:g} weeks and there are {capacity:g}. Cut or split one, or move the date.")
            elif high > capacity:
                notes.append(f"The musts could take {high:g} weeks and there are {capacity:g}. If they run long, the date moves.")
            elif high > capacity * ROOM:
                notes.append(f"The musts could take {high / capacity:.0%} of the time. Above about {ROOM:.0%}, there's little room for surprises.")
        if not any(g == "wont" for g in group.values()):
            notes.append("Nothing is under \"won't, this time\". Write down what people might expect and won't get.")
    return out, notes, fixes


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
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("items")
    p.add_argument("--md", help="also write the tables to this file")
    a = p.parse_args()
    try:
        with open(a.items, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError, RecursionError) as e:
        print(f"Can't read {a.items}: {e}", file=sys.stderr)
        return 1
    bad = check(data)
    if bad:
        print("Fix these first:\n" + "\n".join(f"  {b}" for b in bad))
        return 1
    out, notes, fixes = build(data)
    text = "\n".join(out + ([""] + [f"- FIX: {x}" for x in fixes] + [f"- {x}" for x in notes] if fixes or notes else []))
    print(text)
    if a.md:
        save(a.md, text + "\n")
    return 1 if fixes else 0


if __name__ == "__main__":
    sys.exit(main())
