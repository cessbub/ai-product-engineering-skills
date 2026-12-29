#!/usr/bin/env python3
"""Grade recorded outputs against eval-cases.jsonl. Standard library only.

  run_evals.py eval-cases.jsonl outputs.jsonl
      Grade new outputs. Exits 1 if any case fails or has no output.

  run_evals.py eval-cases.jsonl outputs.jsonl --labels labels.jsonl
      Test the evals themselves on outputs already labelled. Known failures
      must fail and known passes must pass. Exits 1 if any eval disagrees.

  run_evals.py eval-cases.jsonl new.jsonl --before old.jsonl
      Compare two versions on the same cases, and say if it could be luck.

outputs.jsonl has one line per case: {"id": "...", "output": ...}
"id" is the eval case id, or the id of the real case it came from.
Repeat an id to record several runs of one case. Every run has to pass.
"""
import argparse
import json
import math
import sys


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
            sys.exit(f'{path} line {n}: expected an object with an "id" in text')
        rows.append(row)
    return rows


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def problem(check, out):
    """Return what is wrong with the output, or None when it passes."""
    kind = check["kind"]
    if kind in ("contains", "not_contains"):
        text = out if isinstance(out, str) else json.dumps(out, ensure_ascii=False)
        found = check["value"].lower() in text.lower()
        if kind == "contains" and not found:
            return f"does not contain {check['value']!r}"
        if kind == "not_contains" and found:
            return f"contains {check['value']!r}"
        return None

    if isinstance(out, str):
        try:
            out = json.loads(out)
        except json.JSONDecodeError:
            return "output is not valid JSON"
    if not isinstance(out, dict):
        return "output is not a JSON object"
    wanted = check["value"] if kind == "equals_all" else {check["field"]: check["value"]}
    for field, want in wanted.items():
        if field not in out:
            return f"{field} is missing"
        got = out[field]
        if kind == "near":
            ok = is_number(got) and abs(got - want) <= check["within"] + 1e-9
        else:
            ok = got == want and isinstance(got, bool) == isinstance(want, bool)
        if not ok:
            return f"{field}: wanted {want!r}, got {got!r}"
    return None


KINDS = {
    "equals": {"field", "value"},
    "equals_all": {"value"},
    "near": {"field", "value", "within"},
    "contains": {"value"},
    "not_contains": {"value"},
    "judge": set(),
}


def wrong_type(check):
    """Return what is wrong with a check's own values, or None."""
    kind, value = check["kind"], check.get("value")
    if kind in ("equals", "near") and not isinstance(check["field"], str):
        return "field should be text"
    if kind == "near" and not (is_number(value) and is_number(check["within"]) and check["within"] >= 0):
        return "near needs numbers for value and within"
    if kind in ("contains", "not_contains") and not (isinstance(value, str) and value):
        return "value should be text"
    if kind == "equals_all" and not (isinstance(value, dict) and value):
        return "value should list at least one field"
    return None


def check_cases(cases):
    problems, seen = [], set()
    for c in cases:
        check = c.get("check")
        kind = check.get("kind") if isinstance(check, dict) else None
        if c["id"] in seen:
            problems.append(f"{c['id']}: id used twice")
        seen.add(c["id"])
        if c.get("from") is not None and not isinstance(c["from"], str):
            problems.append(f"{c['id']}: from should be text")
        if not isinstance(kind, str) or kind not in KINDS:
            problems.append(f"{c['id']}: check kind must be one of {', '.join(KINDS)}")
        elif KINDS[kind] - check.keys():
            problems.append(f"{c['id']}: check is missing {', '.join(sorted(KINDS[kind] - check.keys()))}")
        elif wrong_type(check):
            problems.append(f"{c['id']}: {wrong_type(check)}")
    if not cases:
        problems.append("there are no cases")
    if problems:
        sys.exit("Fix the eval file first:\n  " + "\n  ".join(problems))


def load_outputs(path):
    outputs = {}
    for r in read(path):
        if "output" not in r:
            sys.exit(f'{path}: {r["id"]} has no "output"')
        outputs.setdefault(r["id"], []).append(r["output"])
    return outputs


def pass_rate(case, outputs):
    runs = outputs.get(case["id"]) or outputs.get(case.get("from"))
    return sum(problem(case["check"], o) is None for o in runs) / len(runs) if runs else None


def compare(cases, old, new):
    """Which cases got better or worse, and how likely that split is by chance."""
    better, worse, shaky, skipped = [], [], [], []
    for c in cases:
        if c["check"]["kind"] == "judge":
            continue
        a, b = pass_rate(c, old), pass_rate(c, new)
        if a is None or b is None:
            skipped.append(c["id"])
            continue
        if b > a:
            better.append(c["id"])
        elif b < a:
            worse.append(c["id"])
        if 0 < b < 1:
            shaky.append(c["id"])
    print("\nCompared with the version before:")
    for label, ids in (("Better", better), ("Worse", worse), ("Changes between runs", shaky), ("Not in both", skipped)):
        print(f"{label}: {len(ids)}" + (f" ({', '.join(ids)})" if ids else ""))
    n, k = len(better) + len(worse), min(len(better), len(worse))
    if not n:
        print("No case changed.")
        return
    # Exact sign test: if the change did nothing, better and worse would be equally likely.
    chance = min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)
    if chance > 0.05:
        print(f"This split could easily be luck: a change that does nothing would look this uneven {chance:.0%} of the time.")
        print("Read the cases that changed, and add more cases like them before deciding.")
    else:
        print(f"Unlikely to be luck ({chance:.1%} for a change that does nothing). Still read the ones that got worse.")


def main():
    p = argparse.ArgumentParser(description="Grade recorded outputs against eval cases.")
    p.add_argument("cases")
    p.add_argument("outputs")
    p.add_argument("--labels", help="labelled cases, to test the evals themselves")
    p.add_argument("--before", help="outputs from the earlier version, to compare")
    a = p.parse_args()

    cases = read(a.cases)
    check_cases(cases)
    outputs = load_outputs(a.outputs)
    labels = {r["id"]: r.get("verdict") for r in read(a.labels)} if a.labels else None

    passed, graded, judged, disagree, untested = 0, 0, [], [], []
    for c in cases:
        if c["check"]["kind"] == "judge":
            judged.append(c["id"])
            continue
        if labels is not None and c.get("made_up"):
            untested.append(c["id"])
            continue
        graded += 1
        source = c.get("from")
        key = c["id"] if c["id"] in outputs else source
        if key in outputs:
            whys = [w for w in (problem(c["check"], o) for o in outputs[key]) if w]
            why = whys[0] if whys else None
            if whys and len(outputs[key]) > 1:
                why = f"failed {len(whys)} of {len(outputs[key])} runs, first: {why}"
        else:
            why = "no output for this case"
        passed += why is None
        print(f"{'FAIL' if why else 'pass'}  {c['id']} (from {source}, {c.get('tests')})" + (f": {why}" if why else ""))
        if labels is not None:
            want = labels.get(source)
            if want not in ("pass", "fail"):
                disagree.append(f"{c['id']}: {source} has no pass or fail label")
            elif key not in outputs:
                disagree.append(f"{c['id']}: no output to test it on")
            elif (why is None) != (want == "pass"):
                disagree.append(f"{c['id']}: {source} is labelled {want}, but the eval says {'fail' if why else 'pass'}")

    print(f"\n{passed} of {graded} passed")
    if judged:
        print(f"Not graded here, needs an LLM judge: {len(judged)} ({', '.join(judged)})")
    if untested:
        print(f"Made-up cases, no labelled output to test them on: {len(untested)} ({', '.join(untested)})")
    if a.before:
        compare(cases, load_outputs(a.before), outputs)
    if labels is None:
        sys.exit(0 if passed == graded else 1)
    if disagree:
        print("Evals that disagree with the labels:\n  " + "\n  ".join(disagree))
        sys.exit(1)
    print("Every eval graded here agrees with the labels.")


if __name__ == "__main__":
    main()
