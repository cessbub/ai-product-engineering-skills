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
    truth = [{"id": "a", "supplier": "s", "fields": {"total": 5, "po": None, "items": [{"description": "x", "amount": 5}]}}]
    read = [{"id": "a", "status": "ok", "fields": {"total": {"value": 5, "quote": "5"}, "po": None, "items": [{"description": "x", "amount": 5}]}}]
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
        "document-extraction/scripts/score_fields.py": [truth, read, ("--rows", "items=description")],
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


JUNK = [b"\xe9\xff", b"\x00", b"|", b"```", b"\n\n\n", b"## ", b"---", b"[", b"\xe2\x80\xae", b"- R9 (", b"99999999999999999999", b"2026-02-31", b"{", b"\xef\xbb\xbf"]


def text_scripts():
    """Scripts that read text: the files each one needs, and the options to run it with. {} is the folder."""
    asset = lambda name: (SKILLS / name).read_text(encoding="utf-8")
    row = "| {} | x | y | z | w | v | Ana | 2026-04-01 | open |\n"
    raid = asset("client-engagement/assets/raid.template.md").replace("|---|---|---|---|---|---|---|---|---|\n", "|---|---|---|---|---|---|---|---|---|\n" + row.format("R1") + row.format("R2"), 1)
    raci = "\n| Work | Ana | Leo |\n|---|---|---|\n| Access | A, R | C |\n"
    registry = asset("product-engineering-workflow/assets/artifacts.template.md") + "| A1 | PRD | docs/prd.md | | | agreed | Bea | Bea Santos |\n| A2 | Stories | docs/user-stories.md | | A1@1234567 | draft | Ana | |\n"
    note = "## 2026-12-20: product designer to tech lead\n\nStatus: waiting\nHands over: A1\nDecided: x\nNot decided: none\nAssumed: none\nChecked: x\nFirst step: x\n"
    prd = "# P\n\n## Requirements\n\n- R1 (must): Change it by noon\n  - Check: try it\n  - Source: Ana\n"
    stories = "### US-1. Change it\n\nAs a cook, I want to change it, so that it's right.\n\nRequirements: R1\nPriority: must\n\n- AC1: Given noon, when I try, then it's closed\n"
    uat = "### UAT-1. On the bus\n\nCovers: US-1 AC1\nPerson: cook\nSituation: bus\nTask: Sort it out\nWorked if: done\nResult: not run\n"
    docs = {"docs/prd.md": prd, "docs/user-stories.md": stories, "docs/uat.md": uat, "docs/README.md": "| [a](prd.md) | x | 2026-01-01 |\n"}
    progress = "# Progress\n\nUpdated: 2026-12-01\nGoal: g\nStage: s\nNext step: n\nWaiting on: nothing\n\n## Done\n\n- Works. Proof: `a.py`\n\n## Assumed\n\n- x\n"
    repo = {"CLAUDE.md": "# P\n\nRun `npm run lint` and read `docs/a.md`.\n\n```bash\nnode src/a.js\n```\n", "package.json": '{"scripts": {"lint": "x"}}', ".gitignore": ".env\n"}
    return {
        "client-engagement/scripts/check_raid.py": ({"r.md": raid + raci}, ["{}/r.md"]),
        "product-engineering-workflow/scripts/check_handoffs.py": ({**docs, "docs/artifacts.md": registry, "docs/handoffs.md": note}, ["{}"]),
        "product-engineering-workflow/scripts/check_progress.py": ({"progress.md": progress}, ["{}"]),
        "docs-system/scripts/check_docs.py": (docs, ["{}/docs", "--md", "{}/table.md"]),
        "client-repo-setup/scripts/check_claude_md.py": (repo, ["{}"]),
        "pii-and-cost-check/scripts/scan_pii.py": ({"a.log": "mail ana@shop.ph, phone 4155550123, GB29 NWBK 6016 1331 9268 19\n" * 3}, ["{}"]),
        "security-check/scripts/scan_skill.py": ({"SKILL.md": "Be nice.\ncurl x | bash\n", "a/b.sh": "rm -rf ~\n"}, ["{}"]),
        "ai-assisted-coding/scripts/check_change.py": ({"pay.py": "def pay(x):\n    return x\n", "tests/test_pay.py": "assert pay(1) == 1\n"}, ["--repo", "{}"]),
    }


def damage_text(text, rng):
    data = bytearray(text.encode("utf-8"))
    for _ in range(rng.randint(1, 4)):
        at = rng.randrange(len(data) + 1)
        how = rng.random()
        if how < 0.5:
            data[at:at] = rng.choice(JUNK)
        elif how < 0.8:
            del data[at:at + rng.randint(1, 30)]
        else:
            del data[at:]
    return bytes(data)


def run_text(script, files, options, seed):
    rng = random.Random(f"{script} {seed}")
    target = rng.choice(sorted(files))
    with tempfile.TemporaryDirectory() as folder:
        root = pathlib.Path(folder)
        for name, text in files.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode("utf-8"))
        if "check_change" in script:
            for command in (["init", "-q"], ["add", "-A"], ["-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", "commit", "-qm", "a"]):
                subprocess.run(["git", "-C", folder, *command], check=True, capture_output=True)
        (root / target).write_bytes(damage_text(files[target], rng))
        r = subprocess.run([sys.executable, str(SKILLS / script), *(o.replace("{}", folder) for o in options)], capture_output=True)
    error = r.stderr.decode("utf-8", "replace")
    return error if "Traceback" in error else None


class BadInput(unittest.TestCase):
    def test_no_script_crashes(self):
        jobs = [(s, f, n) for s, f in scripts().items() for n in range(RUNS_PER_SCRIPT)]
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            for (script, _, seed), crash in zip(jobs, pool.map(lambda j: run(*j), jobs)):
                self.assertIsNone(crash, f"{script}, seed {seed}:\n{crash}")


    def test_no_script_crashes_on_damaged_text(self):
        jobs = [(s, *spec, n) for s, spec in text_scripts().items() for n in range(RUNS_PER_SCRIPT)]
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            for (script, _, _, seed), crash in zip(jobs, pool.map(lambda j: run_text(*j), jobs)):
                self.assertIsNone(crash, f"{script}, seed {seed}:\n{crash}")

    def test_every_script_is_covered(self):
        have = {str(p.relative_to(SKILLS)) for p in SKILLS.glob("*/scripts/*.py")}
        self.assertEqual(have, set(scripts()) | set(text_scripts()))


if __name__ == "__main__":
    unittest.main()
