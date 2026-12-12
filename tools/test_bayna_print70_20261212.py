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

    def test_right_closing_marks_cross_column_witness_and_reuses_ids(self):
        new = json.loads((D / "entries_bayna_print70_20261212.json").read_text())["entries"][6:9]
        self.assertEqual([x["arabic"] for x in new], [N(x) for x in ("بَطَنَ","بَطِيءٌ","بِطِّيخَةٌ")])
        self.assertEqual(new[2]["example_evidence"], ["editorial_example_i3rab_reviewed"])
        for f,i in (("entries.json","l1u15_010"),("entries_level2_07_08.json","l2u08_020"),("entries_bayna_textbook_v3u04_20261210.json","bayna_textbook_v3u04_010")):
            e=next(e for e in json.loads((D / f).read_text())["entries"] if e["id"]==i)
            self.assertEqual(e["source_provenance"]["printed_page"],70)
            self.assertTrue(e["book_references"])
        self.assertEqual(e["source_provenance"]["continued_in_printed_column"],"left")
        self.assertTrue(e["examples_ar"][0].endswith(N("لِبَعْضِ الْقَبَائِلِ.")))
