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

    def test_left_opening_distinguishes_adverb_and_verb_and_keeps_citations(self):
        new = json.loads((D / "entries_bayna_print70_20261212.json").read_text())["entries"][9]
        self.assertEqual(new["arabic"],N("بَعُدَ"))
        self.assertEqual(new["examples_ar"][0],N("بَعُدَتْ عَلَيْهِمُ الشُّقَّةُ."))
        for f,i,end in (
            ("entries_bayna_textbook_v2u09_20261210.json","bayna_textbook_v2u09_013","مِنْ مَرْقَدِنَا."),
            ("entries_verbs_home_20261025.json","editorial_verbs_home_20261025_068","مَا فِي الْقُبُورِ."),
            ("entries.json","l1u11_027","بَعْدَ عُسْرٍ يُسْرًا."),
            ("entries.json","l1u5_035","حُرِّمَ عَلَيْكُمْ."),
        ):
            e=next(e for e in json.loads((D / f).read_text())["entries"] if e["id"]==i)
            self.assertEqual(e["source_provenance"]["printed_page"],70)
            self.assertTrue(e["examples_ar"][1].endswith(N(end)))

    def test_left_closing_keeps_plural_and_original_ids_and_quote_boundaries(self):
        new = json.loads((D / "entries_bayna_print70_20261212.json").read_text())["entries"][10:13]
        self.assertEqual([x["arabic"] for x in new], [N(x) for x in ("بَعْلٌ","بُعُوثٌ","بَعُوضَةٌ")])
        self.assertTrue(new[0]["examples_ar"][1].endswith(N("لِبُعُولَتِهِنَّ.")))
        self.assertEqual(new[1]["source_provenance"]["cross_reference"],N("بَعْث"))
        self.assertTrue(new[2]["examples_ar"][0].endswith(N("فَمَا فَوْقَهَا.")))
        for f,i in (("entries.json","demo21"),("entries_bayna_textbook_v3u10_20261210.json","bayna_textbook_v3u10_014")):
            e=next(e for e in json.loads((D / f).read_text())["entries"] if e["id"]==i)
            self.assertEqual(e["source_provenance"]["pdf_page"],74)
        self.assertIn(N("وَلِمَنْ جَاءَ بِهِ حِمْلُ بَعِيرٍ."),e["examples_ar"])
