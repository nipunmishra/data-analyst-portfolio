import unittest
from generate_data import generate
from run import analyze,HOLDOUT
class InventoryTest(unittest.TestCase):
    def test_time_holdout(self):
        d,i=generate();p,rec,m=analyze(d,i)
        self.assertEqual(len(p),4*HOLDOUT)
        self.assertEqual(p.week.min(),d.week.sort_values().unique()[-HOLDOUT])
        self.assertTrue((rec.recommended_order>=0).all())
        self.assertEqual(len(rec),4)
    def test_reorder_math(self):
        d,i=generate();_,r,_=analyze(d,i)
        self.assertTrue((r.recommended_order==(r.reorder_point-r.on_hand).clip(lower=0)).all())
    def test_no_duplicate(self):
        d,i=generate();d.loc[1,"week"]=d.loc[0,"week"]
        with self.assertRaisesRegex(ValueError,"Duplicate"):
            analyze(d,i)
