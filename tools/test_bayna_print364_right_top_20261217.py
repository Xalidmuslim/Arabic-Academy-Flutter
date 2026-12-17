import json
from pathlib import Path
import unicodedata
import unittest

DATA = Path(__file__).resolve().parents[1] / "assets/data"

def n(s):
    return unicodedata.normalize("NFC", s)

def cards(file):
    return json.loads((DATA / file).read_text())["entries"]

class Print364RightTop(unittest.TestCase):
    def test_existing_prohibition_and_example_boundaries(self):
        items = cards("entries_bayna_textbook_v3u10_20261210.json")
        a = next(x for x in items if x["id"] == "bayna_textbook_v3u10_051")
        self.assertTrue(a["book_references"])
        self.assertEqual(a["example_evidence"][1:3], ["printed_poetic_excerpt", "printed_quran_excerpt"])
        self.assertEqual(a["examples_ar"][1], n("لَا تَنْهَ عَنْ خُلُقٍ وَتَأْتِيَ مِثْلَهُ"))
        self.assertEqual(a["examples_ar"][2], n("وَنَهَى النَّفْسَ عَنِ الْهَوَى"))
    def test_distinct_plurals_and_seed(self):
        a,b,c = cards("entries_bayna_print364_right_top_20261217.json")
        self.assertEqual([x["arabic"] for x in [a,b,c]], list(map(n, ["نَوَائِبُ","نُوَّابٌ","نَوَاةٌ"])))
        self.assertEqual(a["source_provenance"]["cross_reference"], n("نَائِبَةٌ"))
        self.assertEqual(b["source_provenance"]["cross_reference"], n("نَائِبٌ"))
        d = next(x for x in cards("entries_bayna_textbook_v3u04_20261210.json")
                 if x["id"] == "bayna_textbook_v3u04_045")
        self.assertTrue(d["book_references"])
        self.assertEqual(d["source_provenance"]["cross_reference"], n("نَاحِيَةٌ"))
        self.assertEqual(c["source_provenance"]["quran_reference"], "6:95")
        self.assertEqual(c["example_evidence"][1], "printed_quran_excerpt")
