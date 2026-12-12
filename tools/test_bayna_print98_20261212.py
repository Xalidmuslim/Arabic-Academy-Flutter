import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed98Test(unittest.TestCase):
    def test_right_distinguishes_particles_and_preserves_exact_index_refs(self):
        f = "entries_bayna_print98_20261212.json"
        then, there, dregs, eight, yield_, fruits = [
            get(f, f"bayna_print98_20261212_{i:03d}") for i in (1,2,4,5,8,9)
        ]
        fruit_plural = get("entries_bayna_textbook_v3u14_20261207.json", "bayna_textbook_v3u14_028")
        eighty = get("entries_bayna_textbook_v1u9_20261209.json", "bayna_textbook_v1u9_014")
        eighteen = get("entries_bayna_textbook_v1u14_20261209.json", "bayna_textbook_v1u14_011")
        single = get("entries_level3_11_12.json", "l3u11_024")
        for r in (then, there, dregs, eight, yield_, fruits, fruit_plural, eighty, eighteen, single):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (98,102))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertEqual(then["arabic"], N("ثُمَّ"))
        self.assertEqual(there["arabic"], N("ثَمَّ"))
        self.assertEqual(there["source_provenance"]["printed_variant"], N("ثَمَّةَ"))
        self.assertEqual(there["source_provenance"]["quran_reference"], "2:115")
        self.assertEqual(eight["source_provenance"]["printed_paired_form"], N("ثَمَانِيَةٌ"))
        self.assertEqual(eighty["source_provenance"]["quran_reference"], "24:4")
        self.assertEqual(fruits["source_provenance"]["cross_reference"], N("ثَمَرَةٌ"))
        self.assertEqual(fruit_plural["book_references"][0]["printed_glossary_position"], 28)
        self.assertEqual(single["example_evidence"].count("printed_source_example"), 3)
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_left_hadith_printed_variant_and_cross_references(self):
        f = "entries_bayna_print98_20261212.json"
        praise, bull, garlic, garments, previously_married, bulls = [
            get(f, f"bayna_print98_20261212_{i:03d}") for i in (12,15,17,18,19,20)
        ]
        price = get("entries.json", "l1u9_019")
        garment = get("entries.json", "l1u9_012")
        fold = get("entries_bayna_textbook_v3u08_20261210.json", "bayna_textbook_v3u08_016")
        upheaval = get("entries_bayna_textbook_v4u15_20261212.json", "bayna_textbook_v4u15_008")
        for r in (praise, bull, garlic, garments, previously_married, bulls, price, garment, fold, upheaval):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (98,102))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertIn(N("وَلْيَعْتَزِلْ مَسْجِدَنَا"), garlic["examples_ar"][0])
        self.assertEqual(price["source_provenance"]["quran_reference"], "12:20")
        self.assertEqual(fold["source_provenance"]["quran_reference"], "22:9")
        self.assertEqual(fold["book_references"][0]["printed_glossary_position"], 16)
        self.assertEqual(garments["source_provenance"]["cross_reference"], N("ثَوْبٌ"))
        self.assertEqual(upheaval["source_provenance"]["cross_reference"], N("ثَارَ"))
        self.assertEqual(bulls["source_provenance"]["cross_reference"], N("ثَوْرٌ"))
