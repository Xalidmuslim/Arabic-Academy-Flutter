import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"

def N(text):
    return normalize("NFC", text)

def get(file, ident):
    return next(row for row in json.loads((D / file).read_text())["entries"] if row["id"] == ident)

class Printed86Test(unittest.TestCase):
    def test_right_opening_keeps_two_quran_boundaries_and_retains_textbook_ids(self):
        examine = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_001")
        understand = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_002")
        ponder = get("entries_bayna_textbook_v4u03_20261211.json", "bayna_textbook_v4u03_014")
        come_apart = get("entries_bayna_textbook_v2u06_20261210.json", "bayna_textbook_v2u06_020")
        for r in [examine, understand, ponder, come_apart]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (86, 90))
        self.assertEqual(examine["examples_ar"][1], N("وَتَفَقَّدَ الطَّيْرَ فَقَالَ مَا لِيَ لَا أَرَى الْهُدْهُدَ"))
        self.assertEqual(ponder["examples_ar"][1], N("وَيَتَفَكَّرُونَ فِي خَلْقِ السَّمَاوَاتِ وَالْأَرْضِ"))
        self.assertEqual(examine["source_provenance"]["quran_reference"], "27:20")
        self.assertEqual(ponder["source_provenance"]["quran_reference"], "3:191")
        self.assertEqual(come_apart["source_provenance"]["printed_illustration"], "disassembled_car")
        self.assertTrue(ponder["book_references"])
        self.assertTrue(come_apart["book_references"])

    def test_runtime_corpus_includes_page_86(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        self.assertIn("assets/data/entries_bayna_print86_20261212.json", manifest["files"])

    def test_right_middle_does_not_confuse_thinking_understanding_and_excelling(self):
        thought = get("entries_level3_15_16.json", "l3u16_009")
        understand = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_006")
        excel = get("entries_level2_07_08.json", "l2u08_023")
        meet = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_008")
        self.assertEqual(thought["source_provenance"]["cross_reference"], N("فَكَّرَ"))
        self.assertEqual(thought["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(understand["examples_ar"][0], N("تَفَهَّمْتُ سَبَبَ سَفَرِهِ."))
        self.assertEqual(excel["examples_ar"][0], N("تَفَوَّقَ أَحْمَدُ فِي اخْتِبَارِ الرِّيَاضِيَّاتِ."))
        self.assertEqual(meet["examples_ar"][0], N("تَقَابَلَ الصَّدِيقَانِ بَعْدَ طُولِ فِرَاقٍ."))
        self.assertTrue(thought["book_references"])
        self.assertTrue(excel["book_references"])
