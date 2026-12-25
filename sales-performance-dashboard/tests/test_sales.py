import unittest
from run import report

class SalesTest(unittest.TestCase):
    def test_totals(self):
        fields, rows = report()
        self.assertEqual(len(rows), 6)
        self.assertEqual(sum(row[2] for row in rows), 19400)
        self.assertEqual(sum(row[4] for row in rows), 7)

    def test_target_only_region_preserved(self):
        fields, rows = report()
        west = next(dict(zip(fields,r)) for r in rows if r[:2] == ("2026-02","West"))
        self.assertEqual(west["revenue"], 0)
        self.assertEqual(west["achievement_pct"], 0)
        self.assertEqual(west["target_status"], "Below target")

    def test_achievement(self):
        fields, rows = report()
        north = next(dict(zip(fields,r)) for r in rows if r[:2] == ("2026-02","North"))
        self.assertEqual(north["achievement_pct"], 111.11)
        self.assertEqual(north["target_status"], "Met")
