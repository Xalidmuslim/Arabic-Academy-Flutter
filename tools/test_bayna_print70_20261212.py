import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

class PrintedPage70Test(unittest.TestCase):
    def test_opening_separates_homographs_and_keeps_printed_inflection(self):
        new = json.loads((D / "entries_bayna_print70_20261212.json").read_text())["entries"][:6]
        self.assertEqual([x["arabic"] for x in new], [N(x) for x in ("بَطَّةٌ","بَطْحَاءُ","بَطْشٌ","بَطَشَ","بَطَلٌ","بَطَلَ")])
        self.assertEqual([x["source_provenance"]["pdf_page"] for x in new], [74]*6)
        self.assertEqual(new[2]["source_provenance"]["cross_reference"],N("بَطَشَ"))
        self.assertEqual(new[3]["source_provenance"]["printed_inflection"],N("يَبْطُشُ"))
        self.assertIn(N("يَبْطِشُ وَيَبْطُشُ"),new[3]["grammar"][0])
        self.assertEqual(new[3]["example_evidence"],["printed_source_example"]*3)
        self.assertEqual(new[5]["examples_ar"][1],N("فَوَقَعَ الْحَقُّ وَبَطَلَ مَا كَانُوا يَعْمَلُونَ."))
