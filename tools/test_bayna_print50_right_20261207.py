import json
from pathlib import Path
import unittest

BASE = Path(__file__).resolve().parents[1] / "assets/data"


class Print50Right(unittest.TestCase):
    def test_distinct_attestations_and_preserved_id(self):
        f = "assets/data/entries_bayna_print50_20261207.json"
        self.assertIn(f, json.loads((BASE / "corpus_manifest.json").read_text())["files"])
        rows = json.loads((BASE / Path(f).name).read_text())["entries"]
        self.assertEqual(len(rows), 3)
        self.assertTrue(all(x["source_provenance"]["pdf_page"] == 54 for x in rows))
        self.assertEqual(rows[0]["source_provenance"]["cross_reference"], "اشْتَغَلَ")
        self.assertEqual(sum("sura6-aya14" in s for s in rows[2]["sources"]), 2)
        legacy = json.loads((BASE / "entries.json").read_text())["entries"]
        verb = next(x for x in legacy if x["id"] == "l2u01_038")
        self.assertTrue(verb["examples_ar"][2].endswith("وَتَشْتَكِي إِلَى اللَّهِ."))
