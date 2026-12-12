from tools.test_bayna_print88_20261212 import get,N
from pathlib import Path
import json
import unittest

class Printed90Test(unittest.TestCase):
    def test_right_opening_tracks_printed_and_editorial_evidence_separately(self):
        f = "entries_bayna_print90_20261212.json"
        persist, doubt, exercises, cohere = [get(f, f"bayna_print90_20261212_{i:03d}") for i in [1, 2, 3, 4]]
        for r in [persist, doubt, exercises, cohere]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (90, 94))
        self.assertEqual(persist["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(doubt["source_provenance"]["quran_reference"], "53:55")
        self.assertEqual(doubt["examples_ar"][2], N("فَبِأَيِّ آلَاءِ رَبِّكَ تَتَمَارَى"))
        self.assertEqual(exercises["source_provenance"]["cross_reference"], N("تَمْرِينٌ"))
        self.assertEqual(cohere["example_evidence"], ["printed_source_example"] * 2)
        manifest = json.loads(Path("assets/data/corpus_manifest.json").read_text())
        self.assertIn("assets/data/" + f, manifest["files"])

    def test_right_middle_keeps_the_two_roles_of_exactly_distinct(self):
        f = "entries_bayna_print90_20261212.json"
        control = get("entries_bayna_textbook_v3u08_20261210.json", "bayna_textbook_v3u08_015")
        exact, feign, sway = [get(f, f"bayna_print90_20261212_{i:03d}") for i in [6, 7, 8]]
        for r in [control, exact, feign, sway]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (90, 94))
        self.assertIn(N("فَلَمْ يَرُدَّ عَلَيْهِ"), control["examples_ar"][0])
        self.assertTrue(control["book_references"])
        self.assertEqual(exact["source_provenance"]["quran_reference"], "6:154")
        self.assertIn(N("وَتَفْصِيلًا لِكُلِّ شَيْءٍ"), exact["examples_ar"][2])
        self.assertEqual(feign["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(sway["source_provenance"]["printed_illustration"], "swaying_walker")

    def test_right_ending_keeps_three_verse_witnesses_and_the_cross_column_example(self):
        f = "entries_bayna_print90_20261212.json"
        benefit = get("entries_bayna_textbook_v2u14_20261210.json", "bayna_textbook_v2u14_016")
        statue = get("entries_nouns_arts_media_20261026.json", "editorial_arts_20261026_033")
        form = get(f, "bayna_print90_20261212_011")
        for r in [benefit, statue, form]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (90, 94))
        self.assertEqual(benefit["source_provenance"]["quran_reference"], "2:196")
        self.assertTrue(benefit["book_references"])
        self.assertTrue(any(N("أَشْهُرِ الْحَجِّ") in x for x in benefit["additional_meanings_ar"]))
        self.assertEqual(statue["source_provenance"]["quran_reference"], "21:52")
        self.assertEqual(statue["source_provenance"]["printed_illustration"], "statue")
        self.assertEqual(form["source_provenance"]["quran_reference"], "19:17")
        self.assertIn(N("إِنْسَانٍ طَيِّبٍ خِدَاعًا لَهُ"), form["examples_ar"][0])
        self.assertEqual(form["example_evidence"], ["printed_source_example"] * 2)

    def test_left_opening_tracks_the_two_expansion_senses_and_hadith_boundary(self):
        f = "entries_bayna_print90_20261212.json"
        play, expand, revolt = [get(f, f"bayna_print90_20261212_{i:03d}") for i in [12, 13, 15]]
        date = get("entries.json", "l1u5_014")
        for r in [play, expand, revolt, date]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (90, 94))
        self.assertIn(N("لَيْلَةَ أَمْسِ"), play["examples_ar"][0])
        self.assertEqual(expand["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(date["examples_ar"][0], N("اتَّقُوا النَّارَ وَلَوْ بِشِقِّ تَمْرَةٍ"))
        self.assertTrue(date["book_references"])
        self.assertEqual(revolt["example_evidence"], ["printed_source_example"] * 2)

    def test_left_ending_keeps_profession_practice_and_tearing_witnesses(self):
        f = "entries_bayna_print90_20261212.json"
        train = get(f, "bayna_print90_20261212_016")
        nursing = get("entries.json", "l1u8_017")
        exercise = get("entries_daily_education_20261025.json", "editorial_daily_education_20261025_011")
        other = get("entries_nouns_education_20261025.json", "ind_noun_education_20261025_015")
        tear = get("entries_practical_textiles_20261025.json", "editorial_textiles_20261025_071")
        for r in [train, nursing, exercise, tear]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (90, 94))
        self.assertEqual(train["example_evidence"], ["printed_source_example"] * 2)
        self.assertTrue(nursing["book_references"])
        self.assertEqual(exercise["source_provenance"]["printed_illustration"], "players_practicing_on_field")
        self.assertNotIn("source_provenance", other)
        self.assertIn(N("بَعْدَ طُولِ اجْتِمَاعٍ"), tear["examples_ar"][1])
        self.assertEqual(tear["source_provenance"]["printed_illustration"], "ripped_garment")
