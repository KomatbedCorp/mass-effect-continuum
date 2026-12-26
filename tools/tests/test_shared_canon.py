"""Cross-check ADR-0001 and ADR-0002 against the proposed game choices."""
import json
import unittest
from pathlib import Path


DATA = Path(__file__).resolve().parents[2] / "data"


class SharedCanonTests(unittest.TestCase):
    def setUp(self):
        self.canon = json.loads((DATA / "shared-canon.json").read_text(encoding="utf-8"))
        self.dimensions = json.loads((DATA / "world-states.json").read_text(encoding="utf-8"))

    def test_choice_ids_and_known_dimensions(self):
        ids = [row["id"] for row in self.canon["choices"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertNotIn("me3_ending", ids)
        for row in self.canon["choices"] + self.canon["ending_consequences"]:
            if row["id"] in self.dimensions:
                self.assertIn(row["value"], self.dimensions[row["id"]], row["id"])
            for key, value in row.get("conditions", {}).items():
                self.assertIn(value, self.dimensions[key])

    def test_biological_shepard_at_end_of_war(self):
        rows = self.canon["choices"] + self.canon["ending_consequences"]
        expected = {"destroy": "survived", "control": "dead", "synthesis": "dead"}
        for ending in self.dimensions["me3_ending"]:
            with self.subTest(ending=ending):
                outcomes = [
                    row["value"] for row in rows
                    if row["id"] == "shepard_fate"
                    and row.get("conditions", {}).get("me3_ending", ending) == ending
                ]
                self.assertEqual(outcomes, [expected[ending]] if ending in expected else [])
