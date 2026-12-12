import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed99Test(unittest.TestCase):
    def test_right_keeps_vocalized_homographs_and_the_column_continuation(self):
        f = "entries_bayna_print99_20261212.json"
        arrive = get("entries.json", "l1u7_025")
        award = get("entries_level2_07_08.json", "l2u08_001")
        roam = get("entries_bayna_textbook_v2u10_20261210.json", "bayna_textbook_v2u10_016")
        set_, crouch, give = [get(f, f"bayna_print99_20261212_{i:03d}") for i in (4,5,6)]
        serious = get("entries_bayna_textbook_v2u12_20261210.json", "bayna_textbook_v2u12_023")
        for r in (arrive, award, roam, set_, crouch, give, serious):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (99,103))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertEqual(arrive["source_provenance"]["quran_reference"], "89:22")
        self.assertEqual(award["source_provenance"]["printed_plural"], N("جَوَائِزُ"))
        self.assertEqual(roam["source_provenance"]["quran_reference"], "89:9")
        self.assertEqual(set_["source_provenance"]["cross_reference"], N("جَبَرَ"))
        self.assertEqual(crouch["source_provenance"]["quran_references"], ["7:78","7:91"])
        self.assertIn(N("يَجْثُمُ"), crouch["grammar"][0])
        self.assertEqual(give["arabic"], N("جَادَ"))
        self.assertEqual(serious["arabic"], N("جَادٌّ"))
        self.assertTrue(serious["source_provenance"]["printed_example_crosses_column"])
        self.assertEqual(serious["book_references"][0]["printed_glossary_position"], 23)
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_left_keeps_citations_and_existing_cards(self):
        f = "entries_bayna_print99_20261212.json"
        debate = get("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_027")
        gravity = get("entries_advanced_astronomy_20261025.json", "editorial_astronomy_20261025_009")
        neighbor = get("entries_nouns_community_20261025.json", "ind_noun_community_20261026_015")
        ship = get("entries_bayna_textbook_v3u08_20261210.json", "bayna_textbook_v3u08_017")
        flush, pass_, spy = [get(f, f"bayna_print99_20261212_{i:03d}") for i in (11,13,14)]
        for r in (debate, gravity, neighbor, ship, flush, pass_, spy):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (99,103))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertEqual(debate["source_provenance"]["quran_references"], ["58:1","4:109"])
        self.assertEqual(neighbor["source_provenance"]["printed_plural"], N("جِيرَانٌ"))
        self.assertEqual(neighbor["source_provenance"]["quran_reference"], "4:36")
        self.assertEqual(ship["source_provenance"]["quran_reference"], "69:11")
        self.assertEqual(ship["book_references"][0]["printed_glossary_position"], 17)
        self.assertIn(N("لَا يَجُوزُ"), pass_["examples_ar"][1])
