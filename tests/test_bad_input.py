"""Feeds damaged files to every script. A script may refuse them, but it must say why and never crash."""
import concurrent.futures
import copy
import json
import pathlib
import random
import re
import subprocess
import sys
import tempfile
import unittest

SKILLS = pathlib.Path(__file__).resolve().parent.parent / "skills"
ODD = [None, True, 0, -1, 1.5, "", "x", [], ["a"], {}, {"a": 1}, [None], [[1]]]
RUNS_PER_SCRIPT = 25


def examples(path):
    """The JSON examples printed in a skill's reference file."""
    found = []
    for block in re.findall(r"```json\n(.*?)```", (SKILLS / path).read_text(encoding="utf-8"), re.S):
        try:
            found.append(json.loads(block))
        except json.JSONDecodeError:
            found.append([json.loads(line) for line in block.strip().splitlines()])
    return found


def damage(data, rng):
    data, places = copy.deepcopy(data), []

    def walk(owner):
        for key in owner if isinstance(owner, dict) else range(len(owner)):
            places.append((owner, key))
            if isinstance(owner[key], (dict, list)):
                walk(owner[key])

    walk(data)
    owner, key = rng.choice(places)
    if isinstance(owner, dict) and rng.random() < 0.25:
        del owner[key]
    else:
        owner[key] = rng.choice(ODD)
    return data


def scripts():
    ticket = examples("client-call-to-tickets/references/format.md")[0]
    ideas = examples("ai-opportunity-assessment/references/format.md")[0]
    audit = examples("implementation-audit/references/format.md")[0]
    questions, results = examples("rag-architecture/references/design-choices.md")
    asked, _ = examples("data-question-assistant/references/format.md")
    asked = [{"id": q["id"], "rows": [[1, "a"]]} if "sql" in q else q for q in asked]
    answered = [{"id": "q1", "rows": [[1, "a"]]}, {"id": "q2", "error": "timeout"}, {"id": "q3", "refused": True}]
    truth = [{"id": "a", "supplier": "s", "fields": {"total": 5, "po": None}}]
    read = [{"id": "a", "status": "ok", "fields": {"total": {"value": 5, "quote": "5"}, "po": None}}]
    backlog = examples("prioritize-work/references/format.md")[0]
    options = examples("business-case/references/format.md")[0]
    setups = examples("ai-approach/references/format.md")[0]
    labelled = examples("eval-driven-development/references/classification.md")[0]
    days = examples("production-watch/references/reliability-targets.md")[0]
    releases = examples("ci-pipeline/references/delivery-metrics.md")[0]
    feedback, tags = examples("customer-feedback-analysis/references/format.md")
    labels = [
        {"id": "a", "sample": "random", "verdict": "fail", "note": "n", "type": "t", "cause": "model", "severity": "low", "judge": "fail"},
        {"id": "b", "sample": "random", "verdict": "pass", "judge": "pass"},
    ]
    cases = [
        {"id": "e", "from": "a", "check": {"kind": "near", "field": "t", "value": 1, "within": 0.1}},
        {"id": "f", "from": "b", "check": {"kind": "equals_all", "value": {"t": 1}}},
        {"id": "g", "from": "b", "check": {"kind": "contains", "value": "x"}},
    ]
    outputs = [{"id": "a", "output": {"t": 5}}, {"id": "b", "output": {"t": 1}}]
    calls = [{"doc": "a", "model": "m", "input_tokens": 5, "output_tokens": 5}]
    prices = {"m": {"input": 1, "output": 2, "source": "s", "checked": "2026-12-29"}}
    return {
        "client-call-to-tickets/scripts/check_tickets.py": [ticket, "a call"],
        "ai-opportunity-assessment/scripts/assess.py": [ideas],
        "ci-pipeline/scripts/delivery_metrics.py": [releases],
        "production-watch/scripts/error_budget.py": [days, ("--target", "99.5")],
        "ai-approach/scripts/compare_setups.py": [setups],
        "eval-driven-development/scripts/classify_report.py": [labelled],
        "prioritize-work/scripts/rank.py": [backlog],
        "business-case/scripts/compare_costs.py": [options],
        "customer-feedback-analysis/scripts/count_themes.py": [feedback, tags],
        "data-question-assistant/scripts/sql_eval.py": [asked, answered],
        "document-extraction/scripts/score_fields.py": [truth, read],
        "implementation-audit/scripts/check_audit.py": [audit],
        "rag-architecture/scripts/retrieval_eval.py": [questions, results],
        "llm-error-analysis/scripts/tally.py": [labels],
        "llm-error-analysis/scripts/run_evals.py": [cases, outputs],
        "pii-and-cost-check/scripts/llm_cost.py": [calls, prices],
    }


def run(script, files, seed):
    rng = random.Random(f"{script} {seed}")
    target = rng.choice([i for i, f in enumerate(files) if not isinstance(f, (str, tuple))])
    with tempfile.TemporaryDirectory() as folder:
        args = []
        for i, data in enumerate(files):
            if isinstance(data, tuple):  # options, passed on as they are
                args += data
                continue
            data = damage(data, rng) if i == target else data
            if isinstance(data, list):
                data = "".join(json.dumps(row) + "\n" for row in data)
            path = pathlib.Path(folder) / str(i)
            path.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
            args.append(str(path))
        r = subprocess.run([sys.executable, str(SKILLS / script), *args], capture_output=True, text=True)
    return r.stderr if "Traceback" in r.stderr else None


class BadInput(unittest.TestCase):
    def test_no_script_crashes(self):
        jobs = [(s, f, n) for s, f in scripts().items() for n in range(RUNS_PER_SCRIPT)]
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            for (script, _, seed), crash in zip(jobs, pool.map(lambda j: run(*j), jobs)):
                self.assertIsNone(crash, f"{script}, seed {seed}:\n{crash}")


if __name__ == "__main__":
    unittest.main()
