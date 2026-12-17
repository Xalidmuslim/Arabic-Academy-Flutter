import json
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"
F = "entries_bayna_print375_right_middle_20261217.json"


class Print375VerbTest(unittest.TestCase):
    def test_verb_remains_distinct_from_two_saved_noun_ids(self):
        m = json.loads((D / "corpus_manifest.json").read_bytes())
        self.assertEqual(m["files"].count("assets/data/" + F), 1)
        [v] = json.loads((D / F).read_bytes())["entries"]
        self.assertEqual(v["arabic"], "وَتَرَ")
        p = v["source_provenance"]
        self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (375, 378, "47:35"))
        for f, i in (("entries_nouns_health_20261025.json", "ind_noun_health_20261025_064"),
                     ("entries_editorial_health_anatomy_20261027.json", "editorial_health_anatomy_20261027_091")):
            r = next(r for r in json.loads((D / f).read_bytes())["entries"] if r["id"] == i)
            self.assertEqual(r["arabic"], "وَتَرٌ")
