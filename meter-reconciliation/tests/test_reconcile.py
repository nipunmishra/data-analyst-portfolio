import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from reconcile import KEY, read_csv, reconcile

DATA = Path(__file__).resolve().parents[1] / "data"


class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.expected = read_csv(DATA / "expected.csv", (*KEY, "area"))
        self.evidence = read_csv(DATA / "evidence.csv", (*KEY, "evidence_id", "verification_status"))
        self.approvals = read_csv(DATA / "approvals.csv", (*KEY, "approval_status"))
        self.detail, self.exceptions, self.summary = reconcile(self.expected, self.evidence, self.approvals)

    def test_same_site_different_meters(self):
        rows = {r["meter_id"]: r for r in self.detail if r["site_id"] == "DEMO-A"}
        self.assertEqual(rows["001"]["photo_status"], "Verified")
        self.assertEqual(rows["002"]["photo_status"], "Missing")
        self.assertEqual(rows["001"]["approval_status"], "Pending")
        self.assertEqual(rows["002"]["approval_status"], "Pending")

    def test_duplicate_is_not_silently_accepted(self):
        row = next(r for r in self.detail if r["site_id"] == "DEMO-B")
        self.assertEqual(row["photo_status"], "Review")
        self.assertIn("Duplicate evidence", [r["issue"] for r in self.exceptions])

    def test_unexpected_keys(self):
        issues = [r["issue"] for r in self.exceptions if r["site_id"] == "DEMO-Z"]
        self.assertCountEqual(issues, ["Unexpected evidence key", "Unexpected approval key"])

    def test_summary_counts(self):
        self.assertEqual(self.summary["expected_meters"], 5)
        self.assertEqual(self.summary["photo_status"], {"Verified": 2, "Missing": 1, "Review": 2})
        self.assertEqual(self.summary["photo_verification_rate_pct"], 40)
        self.assertEqual(self.summary["approval_status"]["Approved"], 1)
        self.assertEqual(self.summary["exception_rows"], 5)

    def test_duplicate_expected_and_approval(self):
        rows, issues, summary = reconcile(self.expected + [self.expected[0]], self.evidence,
                                          self.approvals + [self.approvals[0]])
        self.assertEqual(summary["expected_meters"], 5)
        self.assertEqual(rows[0]["approval_status"], "Review")
        self.assertIn("Duplicate expected key", [r["issue"] for r in issues])

    def test_empty_inputs(self):
        self.assertIsNone(reconcile([], [], [])[2]["photo_verification_rate_pct"])

    def test_missing_schema_rejected(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            path.write_text("month,site_id\n2026-01,A\n")
            with self.assertRaisesRegex(ValueError, "missing columns"):
                read_csv(path, KEY)


if __name__ == "__main__":
    unittest.main()
