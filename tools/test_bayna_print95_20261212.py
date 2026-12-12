import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed95Test(unittest.TestCase):
    def test_right_1_to_4_preserve_passive_and_glossary_refs(self):
        new = get("entries_bayna_print95_20261212.json", "bayna_print95_20261212_001")
        supply = get("entries_level2_15_16.json", "l2u16_025")
        stop = get("entries.json", "l2u04_045")
        timing = get("entries_nouns_time_planning_20261026.json", "editorial_time_20261026_024")
        for r in (new, supply, stop, timing):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (95, 99))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertIn(N("تُوُفِّيَ"), new["usage_note_ar"])
        self.assertEqual(new["source_provenance"]["quran_reference"], "39:42")
        self.assertTrue(new["examples_ar"][0].endswith(N("حِينَ مَوْتِهَا")))
        self.assertEqual(supply["source_provenance"]["cross_reference"], N("وَفَّرَ"))
        self.assertEqual(timing["source_provenance"]["cross_reference"], N("وَقَّتَ"))
        self.assertEqual(stop["example_evidence"].count("printed_source_example"), 4)
        self.assertFalse(any("printed_source_example" in r["example_evidence"] for r in (supply,timing)))
        self.assertEqual(supply["book_references"][1]["printed_glossary_position"], 19)
        self.assertEqual(stop["book_references"][1]["printed_glossary_position"], 19)
        self.assertIn("assets/data/entries_bayna_print95_20261212.json",json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_right_5_to_9_keep_distinct_senses_and_quranic_witnesses(self):
        f = "entries_bayna_print95_20261212.json"
        lean, rely, delegate = [get(f, f"bayna_print95_20261212_{i:03d}") for i in (6,7,9)]
        sign = get("entries_nouns_community_20261025.json", "ind_noun_community_20261026_066")
        emphasis = get("entries_level4_draft_07_08.json", "l4draft07_013")
        for r in (lean, rely, delegate, sign, emphasis):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (95, 99))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertIn(N("تَوَكُّؤٌ"), lean["grammar"][0])
        self.assertEqual(lean["source_provenance"]["quran_reference"], "20:18")
        self.assertEqual(rely["source_provenance"]["quran_references"], ["65:3", "3:122"])
        self.assertIn(N("تَوْقِيعَكَ"), sign["examples_ar"][1])
        self.assertIn(N("ابْنِ عُصْفُورٍ"), emphasis["usage_note_ar"])
        self.assertIn(N("وَجْهَ الْحَالِ"), emphasis["usage_note_ar"])
        self.assertIn(N("لِتَسَلُّمِ"), delegate["examples_ar"][0])

    def test_left_closes_nine_positions_without_overwriting_textbook_links(self):
        f = "entries_bayna_print95_20261212.json"
        arise, appoint, fish, goat = [get(f, f"bayna_print95_20261212_{i:03d}") for i in (10,12,14,17)]
        take = get("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_054")
        generate = get("entries_bayna_textbook_v2u16_20261210.json", "bayna_textbook_v2u16_022")
        current = get("entries_level2_15_16.json", "l2u16_003")
        stiffen = get("entries_bayna_textbook_v3u14_20261207.json", "bayna_textbook_v3u14_026")
        easy = get("entries_bayna_textbook_v3u02_20261210.json", "bayna_textbook_v3u02_017")
        for r in (arise, take, appoint, generate, fish, current, stiffen, goat, easy):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (95, 99))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertEqual(appoint["source_provenance"]["cross_reference"], N("وَلَّى"))
        self.assertEqual(generate["source_provenance"]["cross_reference"], N("وَلَّدَ"))
        self.assertEqual(generate["book_references"][0]["printed_glossary_position"], 22)
        self.assertEqual(current["book_references"][1]["printed_glossary_position"], 18)
        self.assertIn(N("فَيْعَالٌ"), current["grammar"][0])
        self.assertEqual(stiffen["book_references"][0]["printed_glossary_position"], 26)
        self.assertIn(N("الْمَجَازِيِّ"), stiffen["additional_meanings_ar"][1])
        self.assertEqual(goat["source_provenance"]["printed_plural"], N("تُيُوسٌ"))
        self.assertEqual(take["source_provenance"]["quran_reference"], "53:33")
        self.assertEqual(easy["source_provenance"]["quran_reference"], "73:20")
        self.assertEqual(easy["book_references"][0]["printed_glossary_position"], 17)
