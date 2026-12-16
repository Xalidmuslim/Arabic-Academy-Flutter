import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage318LeftTop(unittest.TestCase):
    def test_plural_card_and_original_mosque(self):
        name = "entries_bayna_print318_left_top_20261216.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertIn(f"assets/data/{name}", m["files"])
        x = entry(name, "bayna_print318_left_top_20261216_1277")
        self.assertEqual(x["source_provenance"]["cross_reference"], "مُسْتَوًى")
        self.assertEqual(x["source_provenance"]["print_column"], "left")
        self.assertEqual(x["arabic"], "مُسْتَوَيَاتٌ")
        self.assertEqual(x["example_evidence"], ["editorial_example_i3rab_reviewed"] * 3)
        x = entry("entries.json", "l1u2_031")
        self.assertEqual(x["source_provenance"]["pdf_page"], 321)
        self.assertEqual(x["example_evidence"][:2], ["printed_source_example"] * 2)

    def test_mosque_textbook_cards_preserve_quotation_boundaries(self):
        file = "entries_bayna_textbook_v1u6_20261209.json"
        a = entry(file, "bayna_textbook_v1u6_031")
        b = entry(file, "bayna_textbook_v1u6_032")
        self.assertEqual(a["source_provenance"]["quran_references"], ["2:144", "2:149", "2:150"])
        self.assertEqual(a["examples_ar"][2], "فَوَلِّ وَجْهَكَ شَطْرَ الْمَسْجِدِ الْحَرَامِ")
        self.assertIn("٤٨٣٨", b["source_provenance"]["hadith_witness_reference"])
        self.assertTrue(b["examples_ar"][1].endswith("إِلَّا الْمَسْجِدَ الْحَرَامَ."))
        self.assertIn("أَفْضَلُ", b["examples_ar"][1])
        for x in (a, b):
            self.assertEqual(x["book_references"][0]["chapter"], 6)
