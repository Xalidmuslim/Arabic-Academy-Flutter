import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed101Test(unittest.TestCase):
    def test_right_keeps_separate_vocalizations_and_the_algebra_as_a_phrase(self):
        f = "entries_bayna_print101_20261213.json"
        a, b, c, d, e = [get(f, f"bayna_print101_20261213_{i:03d}") for i in (1, 4, 5, 7, 8)]
        mountain = get("entries.json", "l1u16_007")
        mountains = get("entries_bayna_textbook_v1u16_20261209.json", "bayna_textbook_v1u16_008")
        algebra = get("entries_bayna_textbook_v4u13_20261212.json", "bayna_textbook_v4u13_017")
        self.assertEqual(a["source_provenance"]["quran_references"], ["59:23", "40:35"])
        self.assertIn(N("عِلْمُ الْجَبْرِ"), b["collocations"])
        self.assertNotEqual(algebra.get("source_provenance", {}).get("printed_page"), 101)
        self.assertEqual(algebra["arabic"], N("جَبْرٌ"))
        self.assertEqual(c["source_provenance"]["quran_reference"], "2:97")
        self.assertEqual([mountain["arabic"], d["arabic"], e["arabic"]], [N("جَبَلٌ"), N("جَبَلَ"), N("جُبْنٌ")])
        self.assertEqual(mountains["source_provenance"]["cross_reference"], N("جَبَلٌ"))
        for r in (a, b, c, d, e, mountain, mountains):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (101,105))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_left_keeps_two_independent_reference_heads_and_printed_hadith_verb(self):
        f = "entries_bayna_print101_20261213.json"
        brow, corpse, deny, denial, holes = [get(f, f"bayna_print101_20261213_{i:03d}") for i in (10, 11, 13, 16, 17)]
        hole = get("entries_nouns_environment_20261025.json", "ind_noun_environment_20261026_123")
        blaze = get("entries_bayna_textbook_v3u13_20261210.json", "bayna_textbook_v3u13_023")
        for r in (brow, corpse, deny, denial, holes, hole, blaze):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (101,105))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertEqual(brow["source_provenance"]["quran_reference"], "37:103")
        self.assertEqual(denial["source_provenance"]["cross_reference"], N("جَحَدَ"))
        self.assertEqual(holes["source_provenance"]["cross_reference"], N("جُحْرٌ"))
        self.assertIn(N("حَتَّى لَوْ دَخَلُوا جُحْرَ ضَبٍّ لَدَخَلْتُمُوهُ."), hole["examples_ar"])
        self.assertEqual(blaze["source_provenance"]["quran_reference"], "81:12")
