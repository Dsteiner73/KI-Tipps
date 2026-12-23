#!/usr/bin/env python3
"""Static contract checks; not a behavioral model or file-redlining test."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = (ROOT / "SKILL.md").read_text()
PRIVACY = (ROOT / "references/privacy-review.md").read_text()
TRACK = (ROOT / "references/tracked-changes.md").read_text()
DASH = (ROOT / "references/output-dashboard.md").read_text()
TESTS = (ROOT / "references/regression-tests.md").read_text()

class Contract(unittest.TestCase):
    def test_identity(self):
        self.assertIn("name: redteam-dokumentenpruefer", SKILL)
        self.assertIn("# RedTeam-Dokumentenprüfer v2.1", SKILL)
        self.assertIn("v2.1", (ROOT / "agents/openai.yaml").read_text())
    def test_output_order(self):
        section = SKILL.split("Halte diese Reihenfolge ein:", 1)[1]
        names = ["Freigabe-Dashboard", "Schlüsselfindings", "Prüfdetails", "CRAP-Test und Faktenlage", "Korrekturvorschlag"]
        for i, name in enumerate(names, 1):
            self.assertRegex(section, rf"(?m)^{i}\. \*\*{name}")
        self.assertIn("zusätzliche Hauptüberschrift", DASH)
    def test_all_linked_refs_exist(self):
        for rel in re.findall(r"\]\((references/[^)]+)\)", SKILL):
            self.assertTrue((ROOT / rel).is_file(), rel)
    def test_privacy_ids(self):
        ids = re.findall(r"(?m)^\| (DSG-\d\d) \|", PRIVACY)
        self.assertEqual(ids, [f"DSG-{i:02d}" for i in range(1, 11)])
    def test_both_gates(self):
        for gate in ("Gate 1", "Gate 2"):
            self.assertIn(gate, SKILL)
            self.assertIn(gate, DASH)
            self.assertIn(gate, PRIVACY)
    def test_evidence_and_gate_override(self):
        for phrase in ("nicht bewertbar", "NO-GO", "gesperrt"):
            self.assertIn(phrase, PRIVACY)
            self.assertIn(phrase, DASH)
        self.assertIn("kein Zusatzscore", PRIVACY)
    def test_no_silent_revision(self):
        for phrase in ("w:trackRevisions", "w:ins", "w:del", "w:commentReference", "Finding-ID", "keine unmarkiert geänderte Datei"):
            self.assertIn(phrase, TRACK)
        self.assertIn("jede tatsächliche Änderung", SKILL)
    def test_privacy_revision_conflict(self):
        self.assertIn("Revisionskopien enthalten gelöschte Inhalte", TRACK)
        self.assertIn("separate ausdrückliche Autorisierung", TRACK)
    def test_regression_suite(self):
        ids = re.findall(r"(?m)^\| (RT-\d\d) \|", TESTS)
        self.assertEqual(ids, [f"RT-{i:02d}" for i in range(1, 45)])
    def test_validator_and_case_isolation(self):
        self.assertIn("Kontextgrenze", SKILL)
        self.assertIn("validate_redline.py", SKILL)
        self.assertTrue((ROOT / "scripts/validate_redline.py").is_file())
        self.assertTrue((ROOT / "scripts/test_redline.py").is_file())
        self.assertTrue((ROOT / "references/test-inputs.md").is_file())
        inputs=(ROOT / "references/test-inputs.md").read_text()
        self.assertEqual(re.findall(r"(?m)^\| (RT-\d\d) \|", inputs), [f"RT-{i:02d}" for i in range(1,45)])
    def test_legacy_references_present(self):
        for name in ("review-framework.md", "document-profiles.md", "crap-test.md", "output-dashboard.md", "original-reviewer-prompt.md"):
            self.assertTrue((ROOT / "references" / name).is_file())

if __name__ == "__main__":
    unittest.main(verbosity=2)
