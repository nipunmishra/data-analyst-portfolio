import unittest
from generate_data import generate
from run import train_evaluate, FEATURES
class ChurnTest(unittest.TestCase):
    def test_deterministic_generator(self):
        self.assertTrue(generate(500).equals(generate(500)))
    def test_split_and_metrics(self):
        _,m,p=train_evaluate(generate())
        self.assertEqual(m["train_rows"]+m["test_rows"],1200)
        self.assertEqual(len(p),300)
        self.assertTrue(p.churn_probability.between(0,1).all())
        self.assertEqual(sum(map(sum,m["confusion_matrix"])),len(p))
    def test_target_not_in_features(self):
        self.assertNotIn("churn_next_30d",FEATURES)
        self.assertNotIn("customer_id",FEATURES)
    def test_invalid_duplicate(self):
        d=generate(500)
        d.loc[1,"customer_id"]=d.loc[0,"customer_id"]
        with self.assertRaisesRegex(ValueError,"Duplicate"):
            train_evaluate(d)
