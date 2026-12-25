"""Offline model regression checks; mutations affect copies only."""
import copy
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from scripts.verify_model import DOCUMENTS, MODEL, ROOT, risk_rating, validate, verify


class ModelTests(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / MODEL).read_text())

    def test_complete_repository(self):
        self.assertEqual(verify(ROOT), (5, 4, 6, 9, 9, 9))

    def test_risk_matrix(self):
        for score, expected in ((1,"Low"),(2,"Low"),(3,"Medium"),(4,"Medium"),(6,"High"),(9,"High")):
            with self.subTest(score=score):
                self.assertEqual(risk_rating(score), expected)

    def test_duplicate_identifier(self):
        self.model["risks"].append(copy.deepcopy(self.model["risks"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            validate(self.model)

    def test_unknown_flow(self):
        self.model["risks"][0]["flows"] = ["F99"]
        with self.assertRaisesRegex(ValueError, "Invalid reference"):
            validate(self.model)

    def test_unknown_asset(self):
        self.model["flows"][0]["assets"] = ["A99"]
        with self.assertRaisesRegex(ValueError, "Invalid reference"):
            validate(self.model)

    def test_unknown_boundary(self):
        self.model["flows"][0]["boundary"] = "B99"
        with self.assertRaisesRegex(ValueError, "Invalid reference"):
            validate(self.model)

    def test_incorrect_rating(self):
        self.model["risks"][0]["rating"] = "Low"
        with self.assertRaisesRegex(ValueError, "Inconsistent risk score"):
            validate(self.model)

    def test_out_of_range_likelihood(self):
        self.model["risks"][0]["likelihood"] = 4
        with self.assertRaisesRegex(ValueError, "Invalid score input"):
            validate(self.model)

    def test_incomplete_stride(self):
        for r in self.model["risks"]:
            if "R" in r["stride"]:
                r["stride"] = ["I"]
        with self.assertRaisesRegex(ValueError, "Incomplete STRIDE"):
            validate(self.model)

    def test_unmatched_control(self):
        self.model["controls"][0]["risk_id"] = "R02"
        with self.assertRaisesRegex(ValueError, "Unmatched control link"):
            validate(self.model)

    def test_unmatched_acceptance_test(self):
        self.model["acceptance_tests"][0]["control_id"] = "C02"
        with self.assertRaisesRegex(ValueError, "Unmatched control/test link"):
            validate(self.model)

    def test_unverified_control_not_claimed_implemented(self):
        self.model["controls"][0]["status"] = "implemented"
        with self.assertRaisesRegex(ValueError, "Unsupported control status"):
            validate(self.model)

    def test_unexecuted_acceptance_check_not_claimed_passed(self):
        self.model["acceptance_tests"][0]["status"] = "passed"
        with self.assertRaisesRegex(ValueError, "Unsupported acceptance-test evidence"):
            validate(self.model)

    def test_no_unjustified_residual_risk(self):
        self.model["risks"][0]["residual"] = "low"
        with self.assertRaisesRegex(ValueError, "Unsupported risk disposition"):
            validate(self.model)

    def copy_docs(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for name in (*DOCUMENTS, MODEL):
            destination = root / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, destination)
        return root

    def test_stale_generated_table(self):
        root = self.copy_docs()
        path = root / "Scenario 1/Risk Summary.md"
        path.write_text(path.read_text() + "\nChanged without model update.\n")
        with self.assertRaisesRegex(ValueError, "Generated document is stale"):
            verify(root)

    def test_broken_local_link(self):
        root = self.copy_docs()
        path = root / "README.md"
        path.write_text(path.read_text() + "\n[missing](Scenario%201/missing.md)\n")
        with self.assertRaisesRegex(ValueError, "Invalid local link"):
            verify(root)

    def test_unclosed_mermaid_fence(self):
        root = self.copy_docs()
        path = root / "HLD.md"
        path.write_text(path.read_text() + "\n```mermaid\nflowchart LR\n")
        with self.assertRaisesRegex(ValueError, "Unclosed fenced code block"):
            verify(root)


if __name__ == "__main__":
    unittest.main()
