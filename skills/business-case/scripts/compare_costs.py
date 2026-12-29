#!/usr/bin/env python3
"""Compare options by cost, benefit and payback time, as ranges. Standard library only.

  compare_costs.py options.json
  compare_costs.py options.json --md costs.md

Every amount is a change from today. Exits 1 if a figure has no source.
"""
import argparse
import json
import sys

MARK = "<!-- Written by compare_costs.py. Changes here are lost when it runs again. -->"
BASES = ("measured", "quote", "said", "guess")
LISTS = ("one_off", "monthly", "benefits_monthly")


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and abs(v) < 1e15


def filled(v):
    return isinstance(v, str) and bool(v.strip())


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("options"), list) or not data["options"]:
        return ['the file needs an "options" list with at least one entry']
    bad, seen = [], set()
    months = data.get("months")
    if not isinstance(months, int) or isinstance(months, bool) or not 1 <= months <= 120:
        bad.append("months should be a whole number from 1 to 120")
        months = 120
    if not filled(data.get("currency")):
        bad.append("currency is empty")
    for n, o in enumerate(data["options"], 1):
        if not isinstance(o, dict):
            bad.append(f"#{n}: should be an object")
            continue
        label = o["id"] if filled(o.get("id")) else f"#{n}"
        if not filled(o.get("id")):
            bad.append(f"{label}: no id")
        elif label in seen:
            bad.append(f"{label}: id used twice")
        seen.add(label)
        if not filled(o.get("name")):
            bad.append(f"{label}: name is empty")
        start = o.get("benefit_starts_month", 1)
        if not isinstance(start, int) or isinstance(start, bool) or not 1 <= start <= months:
            bad.append(f"{label}: benefit_starts_month should be a whole number from 1 to the number of months")
        for f in LISTS:
            lines = o.get(f, [])
            if not isinstance(lines, list):
                bad.append(f"{label}: {f} should be a list")
                continue
            for k, v in enumerate(lines, 1):
                if not isinstance(v, dict):
                    bad.append(f"{label}: {f} #{k} should be an object")
                    continue
                where = f"{label}: {v['what']}" if filled(v.get("what")) else f"{label}: {f} #{k}"
                if not filled(v.get("what")):
                    bad.append(f"{where} doesn't say what it is")
                if not is_number(v.get("low")) or not is_number(v.get("high")):
                    bad.append(f"{where} needs a low and a high number")
                elif not 0 <= v["low"] <= v["high"]:
                    bad.append(f"{where}: low should be 0 or more, and not above high")
                elif v.get("basis") == "guess" and v["low"] == v["high"] != 0:
                    bad.append(f"{where} is a guess, so give a range")
                if v.get("basis") not in BASES:
                    bad.append(f"{where}: basis should be one of {', '.join(BASES)}")
                if not filled(v.get("source")):
                    bad.append(f"{where} has no source")
                if f == "benefits_monthly" and v.get("kind") not in ("money", "time"):
                    bad.append(f"{where}: kind should be money or time")
    return bad


def total(lines, end):
    return sum(v[end] for v in lines)


def work_out(o, months):
    start = o.get("benefit_starts_month", 1)
    one, monthly, gains = (o.get(f, []) for f in LISTS)
    money = [g for g in gains if g["kind"] == "money"]
    time = [g for g in gains if g["kind"] == "time"]

    def net(month, benefit, cost, counted):
        return total(counted, benefit) * max(0, month - start + 1) - total(one, cost) - total(monthly, cost) * month

    def payback(benefit, cost):
        # The first month from which it stays at or above zero.
        if net(months, benefit, cost, money) < 0:
            return None
        month = months
        while month > 1 and net(month - 1, benefit, cost, money) >= 0:
            month -= 1
        return month

    lines = [((v["high"] - v["low"]) * times, v["what"]) for group, times in
             ((one, 1), (monthly, months), (gains, months - start + 1)) for v in group]
    return {"id": o["id"], "name": o["name"], "one": (total(one, "low"), total(one, "high")),
            "monthly": (total(monthly, "low"), total(monthly, "high")),
            "money": (net(months, "low", "high", money), net(months, "high", "low", money)),
            "all": (net(months, "low", "high", gains), net(months, "high", "low", gains)),
            "back": (payback("high", "low"), payback("low", "high")), "earns": bool(money), "time": bool(time),
            "widest": max(lines, default=(0, ""))}


def span(pair):
    low, high = (f"{v:,.0f}" if round(v) else "0" for v in pair)
    return low if low == high else f"{low} to {high}"


def build(data):
    months, options = data["months"], list(data["options"])
    if not any(o["id"] == "nothing" for o in options):
        options.insert(0, {"id": "nothing", "name": "Do nothing"})
    rows = [work_out(o, months) for o in options]
    out = [f"All figures are in {data['currency'].strip()}, and are changes from today over {months} months.", "",
           "| Option | Up front | Each month | Result in money | With saved time counted | Pays back |", "|---|---|---|---|---|---|"]
    notes = []
    for r in rows:
        best, worst = r["back"]
        if not r["earns"]:
            back = "-" if r["id"] == "nothing" else "no money benefit"
        elif best is None:
            back = "not in this time"
        elif worst is None:
            back = f"month {best} at best, maybe never"
        else:
            back = f"month {best}" if best == worst else f"month {best} to {worst}"
        name = r["name"].replace("|", "/").replace("\n", " ")
        out.append(f"| {name} | {span(r['one'])} | {span(r['monthly'])} | {span(r['money'])} | {span(r['all']) if r['time'] else '-'} | {back} |")
        if r["money"][0] < 0 < r["money"][1]:
            notes.append(f"{r['name']} could gain or lose money. Check \"{r['widest'][1]}\" first, because it's the least certain figure.")
        elif r["widest"][0] > 0:
            notes.append(f"{r['name']}: the least certain figure is \"{r['widest'][1]}\".")
        if r["time"] and r["money"][1] <= 0 < r["all"][1]:
            notes.append(f"{r['name']} only pays off if the saved time becomes money. Ask what people will do with it.")
    by_low = sorted(rows, key=lambda r: -r["money"][0])
    # Against every other option, because one with a poor worst case can still have the best best case.
    if len(by_low) > 1 and by_low[0]["money"][0] > max(r["money"][1] for r in by_low[1:]):
        notes.append(f"On money alone, {by_low[0]['name']} comes out ahead even at its worst.")
    else:
        notes.append("On money alone, no option clearly wins, because the ranges overlap.")
    return out, notes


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
    p.add_argument("options")
    p.add_argument("--md", help="also write the table to this file")
    a = p.parse_args()
    try:
        with open(a.options, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError, RecursionError) as e:
        print(f"Can't read {a.options}: {e}", file=sys.stderr)
        return 1
    bad = check(data)
    if bad:
        print("Fix these first:\n" + "\n".join(f"  {b}" for b in bad))
        return 1
    out, notes = build(data)
    text = "\n".join(out + [""] + [f"- {x}" for x in notes])
    print(text)
    if a.md:
        save(a.md, text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
