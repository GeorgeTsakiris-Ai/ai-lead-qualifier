import unittest
from lead_qualifier import validate_result

class Rules(unittest.TestCase):
    def test_thresholds(self):
        for score, tier in [(1,'Cold'),(39,'Cold'),(40,'Warm'),(69,'Warm'),(70,'Hot'),(100,'Hot')]:
            with self.subTest(score=score):
                self.assertEqual(validate_result(dict(score=score,tier='wrong',reasoning='fit',next_action='review',key_signals=[]))['tier'],tier)
    def test_invalid(self):
        for score in [True,None,0,101,1.5,'70']:
            with self.subTest(score=score), self.assertRaisesRegex(ValueError,'score'):
                validate_result(dict(score=score))
    def test_incomplete(self):
        with self.assertRaises(ValueError):
            validate_result({'score':75})
