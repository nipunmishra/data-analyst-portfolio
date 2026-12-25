import unittest
from decimal import Decimal
from reconcile import load_records, reconcile, HERE

class TestFinancialReconciliation(unittest.TestCase):
    def test_sample_status(self):
        rows = reconcile(load_records(HERE/"data/ledger.csv"), load_records(HERE/"data/bank.csv"))
        self.assertEqual([r["status"] for r in rows],
            ["Matched","Matched","Amount mismatch","Ledger only","Bank only"])
        self.assertEqual(rows[2]["difference"],Decimal("10.00"))

    def test_duplicate_is_reviewed(self):
        rows = reconcile({"X":[Decimal("1"), Decimal("2")]},{"X":[Decimal("3")]})
        self.assertEqual(rows[0]["status"],"Duplicate reference")
        self.assertIsNone(rows[0]["difference"])

    def test_exact_decimal(self):
        rows = reconcile({"X":[Decimal("0.10")+Decimal("0.20")]},{"X":[Decimal("0.30")]})
        self.assertEqual(rows[0]["status"],"Matched")
