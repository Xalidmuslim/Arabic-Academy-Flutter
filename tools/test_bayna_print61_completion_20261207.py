import json
import unittest
from pathlib import Path
import unicodedata as U

P = Path(__file__).resolve().parents[1] / "assets/data"


class PrintedPage61CompletionTest(unittest.TestCase):
    def test_left_column(self):
        new = json.loads((P / "entries_bayna_print61_20261207.json").read_text())["entries"]
        self.assertEqual(len(new), 10)
        self.assertEqual([x["arabic"] for x in new[-5:]], [U.normalize("NFC", t) for t in
                         ["اِنْقَشَعَ", "اِنْقَضَّ", "اِنْقَضَى", "اِنْقِلَابٌ", "اِنْقَلَبَ"]])
        old = json.loads((P / "entries_level2_15_16.json").read_text())["entries"]
        row = next(x for x in old if x["id"] == "l2u16_037")
        self.assertIn(U.normalize("NFC", "اِنْقَطَعَ التَّيَّارُ لِسَاعَةٍ."), row["examples_ar"])
        for x in new[-5:] + [row]:
            self.assertEqual(x["source_provenance"]["printed_page"], 61)
            self.assertEqual(x["source_provenance"]["pdf_page"], 65)
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in new[-5:] + [row]],
                         [2, 4, 2, 0, 3, 3])
        self.assertIn("sura18-aya77", " ".join(new[-4]["sources"]))
        self.assertIn("sura3-aya144", " ".join(new[-1]["sources"]))
