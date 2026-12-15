import json
import unicodedata
import unittest
from pathlib import Path


class Print204RightTest(unittest.TestCase):
    def test_homographs_and_quotation_bounds(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        f = "entries_bayna_print204_right_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "صَلَوَاتٌ", "صَلَى", "صَمَّ", "صِمَاخٌ", "صَمْتٌ", "صَمَدَ", "صَمْغٌ",
        ])))
        self.assertEqual(rows[0]["source_provenance"]["cross_reference"], n("صَلَاةٌ"))
        self.assertEqual(rows[1]["source_provenance"]["quran_reference"], "92:15; 87:12; 19:70")
        self.assertIn(n("يَصْلِي"), rows[1]["grammar"][0])
        self.assertIn(n("يَصْلَى"), rows[1]["grammar"][0])
        self.assertTrue(rows[1]["examples_ar"][2].endswith(n("صِلِيًّا")))
        self.assertEqual(rows[2]["example_evidence"][1], "printed_quran_excerpt")
        self.assertTrue(rows[2]["examples_ar"][1].endswith(n("ثُمَّ عَمُوا وَصَمُّوا")))
        self.assertEqual(rows[4]["source_provenance"]["cross_reference"], n("صَمَتَ"))
        prayer = next(e for e in obj("entries.json")["entries"] if e["id"] == "l1u2_036")
        self.assertEqual(prayer["arabic"], n("صَلَّى"))
        self.assertEqual(prayer["source_provenance"]["printed_page"], 204)
