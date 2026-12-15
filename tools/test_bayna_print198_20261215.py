import json
import unicodedata
import unittest
from pathlib import Path


class Print198Test(unittest.TestCase):
    def test_examples_boundaries_and_homographs(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        right = "entries_bayna_print198_right_top_20261215.json"
        left = "entries_bayna_print198_left_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(all(f"assets/data/{f}" in files for f in (right, left)))
        shake, charge = json.loads((data / right).read_text())["entries"]
        dye, child, boys, smallboys, handsome, wake = json.loads((data / left).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in (shake, charge, dye, child, boys, smallboys, handsome, wake)],
                         list(map(n, ["صَافَحَ", "صَالَ", "صَبَغَ", "صَبِيٌّ", "صِبْيَانٌ", "صِبْيَةٌ", "صَبِيحٌ", "صَحَا"])))
        self.assertEqual(shake["example_evidence"][1], "printed_hadith_excerpt_nasai_4181")
        self.assertEqual(child["example_evidence"][:2], ["printed_quran_excerpt_19_29", "printed_quran_full_verse_19_12"])
        self.assertEqual(wake["source_provenance"]["example_continuation_pdf_page"], 203)
        self.assertEqual(wake["examples_ar"][1], n("صَحَا الْغَافِلُ مِنْ غَفْلَتِهِ."))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())["entries"] if e["id"] == ident)

        morning = row("entries.json", "l1u4_034")
        fast = row("entries_level2_11_12.json", "l2u11_029")
        health = row("entries_bayna_textbook_v2u06_20261210.json", "bayna_textbook_v2u06_039")
        self.assertEqual(morning["source_provenance"]["example_continuation_print_column"], "left")
        self.assertTrue(fast["examples_ar"][0].endswith(n("الْيَوْمَ إِنْسِيًّا")))
        self.assertTrue(any("رَسُولِ" in x for x in health["examples_ar"]))
