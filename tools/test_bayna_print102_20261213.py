import json
from pathlib import Path
import unittest
from tools.test_bayna_print88_20261212 import N, get

class Printed102Test(unittest.TestCase):
    def test_right_keeps_verb_and_noun_and_distinguishes_two_wall_plurals(self):
        f = "entries_bayna_print102_20261213.json"
        verb, grave, walls_u, walls_s = [get(f, f"bayna_print102_20261213_{i:03d}") for i in (1,5,7,8)]
        grandpa = get("entries.json", "l1u2_008")
        very = get("entries_bayna_textbook_v1u5_20261209.json", "bayna_textbook_v1u5_008")
        wall = get("entries_bayna_textbook_v4u12_20261212.json", "bayna_textbook_v4u12_014")
        schedule = get("entries.json", "l1u7_003")
        for r in (verb, grave, walls_u, walls_s, grandpa, very, wall, schedule):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (102,106))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertEqual((verb["arabic"], N(grandpa["arabic"])), (N("جَدَّ"), N("جَدٌّ")))
        self.assertEqual(wall["source_provenance"]["printed_plurals"], [N("جُدْرَانٌ"), N("جُدُرٌ")])
        self.assertEqual((walls_u["arabic"], walls_s["arabic"]), (N("جُدُرٌ"), N("جُدْرَانٌ")))
        self.assertEqual(walls_s["source_provenance"]["cross_reference"], N("جِدَارٌ"))
        self.assertEqual(grave["source_provenance"]["quran_reference"], "70:43")
        self.assertTrue(schedule["source_provenance"]["printed_entry_crosses_column"])
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_left_does_not_conflate_courage_cause_and_medical_witness(self):
        f = "entries_bayna_print102_20261213.json"
        disease, trunk, courageous, courage, due_to = [get(f, f"bayna_print102_20261213_{i:03d}") for i in (12,15,16,17,18)]
        self.assertEqual((courageous["arabic"], courage["arabic"], due_to["arabic"]), (N("جَرُؤَ"), N("جُرْأَةٌ"), N("جَرَّاء")))
        self.assertEqual(trunk["source_provenance"]["quran_reference"], "19:25")
        self.assertEqual(disease["source_provenance"]["hadith_reference"], "Bukhari 5707")
        self.assertTrue(disease["source_provenance"]["definition_updated_against_modern_reference"])
        self.assertIn("https://www.who.int/ar/news-room/fact-sheets/detail/leprosy", disease["sources"])
        self.assertNotIn(N("تَسْقُطُ فِيهِ أَطْرَافُ الْجِسْمِ"), disease["meaning_ar"])
        for ident, path in (("demo18", "entries.json"), ("l3u11_017", "entries_level3_11_12.json"), ("ind_adjective_context_20261025_179","entries_adjectives_context_20261025.json")):
            row = get(path, ident)
            self.assertEqual(row["source_provenance"]["printed_page"], 102)
            self.assertEqual(row["source_provenance"]["printed_plural"], N("جُدُدٌ"))
