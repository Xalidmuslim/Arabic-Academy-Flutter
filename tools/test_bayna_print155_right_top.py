import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
FILE="entries_bayna_print155_right_top_20261213.json"
def n(s):
    return normalize("NFC",s)

class BaynaPrint155RightTopTest(unittest.TestCase):
    def test_anchoring_and_printed_plural_cross_reference(self):
        rows=json.loads((ROOT/FILE).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows],["رَسَا","رَسَائِلُ"])
        self.assertIn("يَرْسُو",rows[0]["grammar"][0])
        self.assertEqual(rows[0]["examples_ar"][1],"وَجِفَانٍ كَالْجَوَابِ وَقُدُورٍ رَاسِيَاتٍ")
        self.assertEqual(rows[1]["source_provenance"]["cross_reference"],"رِسَالَةٌ")
        self.assertEqual(rows[1]["source_provenance"]["pdf_page"],159)
    def test_letter_preserves_both_original_textbook_positions(self):
        e=next(x for x in json.loads((ROOT/"entries.json").read_text())["entries"] if x["id"]=="l2u04_021")
        self.assertEqual([r["index"] for r in e["book_references"] if r["source_type"]=="print_textbook_index_position"],[60,61])
        self.assertEqual(e["source_provenance"]["printed_plurals"],["رَسَائِلُ","رِسَالَاتٌ"])
        self.assertEqual(e["examples_ar"][2],n("اللَّهُ أَعْلَمُ حَيْثُ يَجْعَلُ رِسَالَتَهُ"))
