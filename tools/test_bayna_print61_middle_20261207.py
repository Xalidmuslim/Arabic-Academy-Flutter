import json
import unittest
from pathlib import Path
import unicodedata as U

P = Path(__file__).resolve().parents[1] / "assets/data"


class PrintedPage61MiddleTest(unittest.TestCase):
    def test_scoped_updates(self):
        new = json.loads((P / "entries_bayna_print61_20261207.json").read_text())["entries"][:5]
        self.assertEqual(len(new), 5)
        self.assertEqual([x["arabic"] for x in new[-3:]], ["اِنْقَادَ", "اِنْقَرَضَ", "اِنْقَسَمَ"])
        textiles = json.loads((P / "entries_practical_textiles_20261025.json").read_text())["entries"]
        old = next(x for x in textiles if x["id"] == "editorial_textiles_20261025_076")
        self.assertEqual(old["source_provenance"]["printed_page"], 61)
        self.assertIn(U.normalize("NFC", "اِنْفَكَّ الزِّرُّ مِنَ الْقَمِيصِ."), old["examples_ar"])
        self.assertIn(U.normalize("NFC", "مَا انْفَكَّ يَسْأَلُ عَنْكَ."), old["examples_ar"])
        self.assertEqual(new[-1]["source_provenance"]["pdf_page"], 65)
        self.assertEqual(new[-1]["example_evidence"], ["printed_source_example"] * 2)
        self.assertFalse(any("اللَّاتِينِيَّةُ" in t for t in new[-2]["examples_ar"]))
