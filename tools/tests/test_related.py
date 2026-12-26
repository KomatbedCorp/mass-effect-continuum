import unittest

from tools.related import lookup


class LookupTests(unittest.TestCase):
    def test_direct_and_reverse(self):
        rows = {
            "A": {"source_ids": ["B", "missing"], "conditions": {"x": "y"}},
            "B": {"title": "source"},
            "C": {"states": [{"claim_ids": ["A"]}]},
            "D": {"depends_on": ["A"]},
            "E": {"payoff_event_id": "A"},
            "F": {"title": "A", "payoff_event_id": None},
        }
        result = lookup(rows, "A")
        self.assertEqual(result["direct"], {"B": rows["B"]})
        self.assertEqual(result["unresolved"], ["missing"])
        self.assertEqual(result["referenced_by"], ["C", "D", "E"])
        self.assertEqual(result["record"]["conditions"], {"x": "y"})

    def test_unknown(self):
        with self.assertRaises(ValueError):
            lookup({}, "missing")
