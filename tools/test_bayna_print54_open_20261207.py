"""Check the printed boundaries, separate senses and stable legacy IDs."""
import json
import unittest
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class BaynaPrint54OpenTest(unittest.TestCase):
    def test_print54_open(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())["files"]
        path = "entries_bayna_print54_20261207.json"
        self.assertIn("assets/data/" + path, manifest)
        rows = json.loads((DATA / path).read_text())["entries"]
        self.assertEqual([r["arabic"] for r in rows[:2]], ["اِقْتَصَدَ", "اِقْتَصَرَ"])
        self.assertEqual(rows[0]["examples_ar"][1], N("﴿مِنْهُمْ أُمَّةٌ مُقْتَصِدَةٌ وَكَثِيرٌ مِنْهُمْ سَاءَ مَا يَعْمَلُونَ﴾"))
        self.assertTrue(rows[0]["additional_meanings_ar"])
        for e in rows[:2]:
            self.assertEqual(e["source_provenance"]["printed_page"], 54)
            self.assertEqual(e["source_provenance"]["pdf_page"], 58)
            self.assertEqual(e["example_evidence"], ["printed_source_example"] * 2)
        for stem,key in [("level2_13_14","l2u13_017"),("level4_draft_03_04","l4draft04_001"),("adjectives_context_20261025","ind_adjective_context_20261025_057")]:
            records = json.loads((DATA / f"entries_{stem}.json").read_text())["entries"]
            e = next(r for r in records if r["id"] == key)
            self.assertEqual(e["source_provenance"]["pdf_page"],58)
            if key == "ind_adjective_context_20261025_057":
                self.assertEqual(e["example_evidence"][0],"printed_source_collocation")
                self.assertIn(N("اِخْتَارَ الْعَامِلُ حَلًّا اِقْتِصَادِيًّا."),e["examples_ar"])
            else:
                self.assertEqual(e["source_provenance"]["cross_reference"], "اقْتَصَدَ")
                self.assertTrue(e["book_references"])
                self.assertIn(N("يَتَطَوَّرُ اقْتِصَادُ الْبَلَدِ."),e["examples_ar"])
                self.assertIn(N("تَأَثَّرَ الِاقْتِصَادُ بِتَغَيُّرِ الْأَسْعَارِ."),e["examples_ar"])
