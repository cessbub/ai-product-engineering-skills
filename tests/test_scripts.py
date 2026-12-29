"""Runs each skill's script the way a user would. Standard library only."""
import json
import pathlib
import re
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"


class ScriptTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def write(self, name, content):
        path = self.dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, list):
            content = "".join(json.dumps(row) + "\n" for row in content)
        elif isinstance(content, dict):
            content = json.dumps(content)
        path.write_text(content, encoding="utf-8")
        return str(path)

    def run_script(self, script, *args):
        r = subprocess.run([sys.executable, str(SKILLS / script), *map(str, args)], capture_output=True, text=True)
        self.assertNotIn("Traceback", r.stderr)
        return r.returncode, r.stdout + r.stderr


class SkillFiles(unittest.TestCase):
    def test_every_skill_has_a_name_and_description(self):
        folders = [p for p in SKILLS.iterdir() if p.is_dir()]
        self.assertTrue(folders)
        for folder in folders:
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            head = text.split("---")[1]
            self.assertIn(f"\nname: {folder.name}\n", head)
            description = re.search(r"\ndescription: (.+)\n", head).group(1)
            self.assertLessEqual(len(description), 1024, folder.name)
            # An unquoted ": " inside a one-line value isn't valid YAML.
            self.assertNotIn(": ", description, folder.name)

    def test_files_named_in_skills_exist(self):
        for skill in SKILLS.glob("*/SKILL.md"):
            text = skill.read_text(encoding="utf-8")
            for name in re.findall(r"(?:<skill-folder>/|`)((?:scripts|references|assets)/[\w.-]+)", text):
                self.assertTrue((skill.parent / name).exists(), f"{skill.parent.name}: {name}")


class Tally(ScriptTest):
    script = "llm-error-analysis/scripts/tally.py"
    fail = {"id": "a", "sample": "random", "verdict": "fail", "note": "n", "type": "t", "cause": "model", "severity": "low"}

    def test_complaints_stay_out_of_the_failure_rate(self):
        rows = [self.fail, {"id": "b", "sample": "random", "verdict": "pass"}, {**self.fail, "id": "c", "sample": "targeted"}]
        code, out = self.run_script(self.script, self.write("l.jsonl", rows))
        self.assertEqual(code, 0)
        self.assertIn("random cases only: 1 of 2", out)

    def test_rejects_a_failure_without_a_note(self):
        code, out = self.run_script(self.script, self.write("l.jsonl", [{**self.fail, "note": ""}]))
        self.assertEqual(code, 1)
        self.assertIn("needs a note", out)


class RunEvals(ScriptTest):
    script = "llm-error-analysis/scripts/run_evals.py"
    case = {"id": "e1", "from": "r1", "tests": "t", "check": {"kind": "equals", "field": "po", "value": None}}

    def test_known_bad_output_fails_and_agrees_with_its_label(self):
        cases = self.write("c.jsonl", [self.case])
        outputs = self.write("o.jsonl", [{"id": "r1", "output": {"po": "PO-1"}}])
        self.assertEqual(self.run_script(self.script, cases, outputs)[0], 1)
        labels = self.write("l.jsonl", [{"id": "r1", "verdict": "fail"}])
        self.assertEqual(self.run_script(self.script, cases, outputs, "--labels", labels)[0], 0)

    def test_one_bad_run_out_of_two_fails_the_case(self):
        outputs = self.write("o.jsonl", [{"id": "e1", "output": {"po": None}}, {"id": "e1", "output": {"po": "x"}}])
        code, out = self.run_script(self.script, self.write("c.jsonl", [self.case]), outputs)
        self.assertEqual(code, 1)
        self.assertIn("failed 1 of 2 runs", out)


class CheckTickets(ScriptTest):
    script = "client-call-to-tickets/scripts/check_tickets.py"

    def ticket(self, **changes):
        return {
            "summary": "s",
            "tickets": [{
                "id": "T1", "title": "t", "kind": "stated", "why": "w", "done_when": ["d"], "priority": "now",
                "priority_reason": "p", "evidence": [{"quote": "which ones are late"}], **changes,
            }],
        }

    def test_finds_a_real_quote_across_lines(self):
        call = self.write("call.txt", "[00:01:00] Ana: I want to know which\nones are late.")
        self.assertEqual(self.run_script(self.script, self.write("t.json", self.ticket()), call)[0], 0)

    def test_rejects_an_invented_quote_and_a_missing_link(self):
        call = self.write("call.txt", "[00:01:00] Ana: hello")
        code, out = self.run_script(self.script, self.write("t.json", self.ticket(blocked_by=["Q1"])), call)
        self.assertEqual(code, 1)
        self.assertIn("not in the transcript", out)
        self.assertIn("blocked_by Q1", out)

    def test_warns_about_missing_minutes(self):
        call = self.write("call.txt", "[00:01:00] Ana: which ones are late\n[00:09:00] Ben: ok")
        self.assertIn("jumps from 00:01:00 to 00:09:00", self.run_script(self.script, self.write("t.json", self.ticket()), call)[1])


class ScanPii(ScriptTest):
    script = "pii-and-cost-check/scripts/scan_pii.py"

    def test_finds_and_masks(self):
        path = self.write("app.log", "user ana@realshop.co paid GB82 WEST 1234 5698 7654 32 card 4111 1111 1111 1111")
        code, out = self.run_script(self.script, path)
        self.assertEqual(code, 1)
        for kind in ("email", "bank account (IBAN)", "card number"):
            self.assertIn(kind, out)
        for secret in ("ana@", "WEST", "4111"):
            self.assertNotIn(secret, out)

    def test_reads_sqlite_and_admits_when_nothing_was_scanned(self):
        db = sqlite3.connect(self.dir / "app.db")
        db.execute("CREATE TABLE notes (body TEXT)")
        db.execute("INSERT INTO notes VALUES ('pay GB82 WEST 1234 5698 7654 32')")
        db.commit()
        db.close()
        code, out = self.run_script(self.script, self.dir / "app.db")
        self.assertEqual(code, 1)
        self.assertIn("notes.body row 1: bank account", out)
        (self.dir / "x.bin").write_bytes(b"\0\1\2")
        self.assertIn("Nothing could be scanned", self.run_script(self.script, self.dir / "x.bin")[1])

    def test_ignores_dates_ids_and_example_addresses(self):
        path = self.write("ok.txt", "2026-12-29T10:15:00 order 1234567890123 a@example.com v1.2.3 total 1,200.00")
        self.assertEqual(self.run_script(self.script, path)[0], 0)


class LlmCost(ScriptTest):
    script = "pii-and-cost-check/scripts/llm_cost.py"
    calls = [{"doc": "a", "model": "m", "input_tokens": 1_000_000, "output_tokens": 0}] * 2

    def test_counts_retries_in_the_cost_of_a_document(self):
        prices = {"m": {"input": 2, "output": 10, "source": "https://example.com", "checked": "2026-12-29"}}
        code, out = self.run_script(self.script, self.write("c.jsonl", self.calls), self.write("p.json", prices), "--docs-per-month", 10)
        self.assertEqual(code, 0)
        self.assertIn("Average per document: $4.0000", out)
        self.assertIn("Per month at 10 documents: $40.00", out)

    def test_refuses_a_price_with_no_source(self):
        prices = {"m": {"input": 2, "output": 10}}
        self.assertEqual(self.run_script(self.script, self.write("c.jsonl", self.calls), self.write("p.json", prices))[0], 1)


class CheckClaudeMd(ScriptTest):
    script = "client-repo-setup/scripts/check_claude_md.py"

    def test_finds_missing_paths_and_scripts(self):
        self.write("package.json", {"scripts": {"test": "node --test"}})
        self.write("src/app.ts", "")
        self.write("CLAUDE.md", "Start at `src/app.ts`, then `src/gone.ts`.\n\n```bash\nnpm run test\nnpm run deploy\nnode src/old.ts\n```\n")
        code, out = self.run_script(self.script, self.dir)
        self.assertEqual(code, 1)
        self.assertIn("src/gone.ts doesn't exist", out)
        self.assertIn('no "deploy" script', out)
        self.assertIn("src/old.ts doesn't exist", out)
        self.assertNotIn("src/app.ts", out)

    def test_points_out_leftover_template_text(self):
        self.write("CLAUDE.md", (SKILLS / "client-repo-setup/assets/CLAUDE.template.md").read_text(encoding="utf-8"))
        code, out = self.run_script(self.script, self.dir)
        self.assertEqual(code, 1)
        self.assertIn("leftover template text: [command]", out)


if __name__ == "__main__":
    unittest.main()
