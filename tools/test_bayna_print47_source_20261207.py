import json
from pathlib import Path
import unittest


class Print47(unittest.TestCase):
    p = Path("assets/data")
    name = "entries_bayna_print47_20261207.json"

    def rows(self, filename):
        return json.loads((self.p / filename).read_text())["entries"]

    def test_right_opening_does_not_insert_duplicate_cards(self):
        self.assertIn(str(self.p / self.name), json.loads((self.p / "corpus_manifest.json").read_text())["files"])
        rows = self.rows(self.name)[:2]
        self.assertEqual([e["arabic"] for e in rows], ["اِسْتَقَامَ", "اِسْتَقْبَحَ"])
        self.assertEqual(rows[0]["examples_ar"][1], "﴿وَأَلَّوِ اسْتَقَامُوا عَلَى الطَّرِيقَةِ لَأَسْقَيْنَاهُمْ مَاءً غَدَقًا﴾")
        self.assertEqual(rows[0]["example_evidence"].count("printed_source_example"), 3)
        for fn, key in [
            ("entries_daily_travel_20261025.json", "editorial_daily_travel_20261025_047"),
            ("entries_nouns_community_20261025.json", "ind_noun_community_20261026_127"),
        ]:
            e = next(x for x in self.rows(fn) if x["id"] == key)
            self.assertEqual(e["source_provenance"]["cross_reference"], "اسْتَقْبَلَ")
            self.assertEqual(e["example_evidence"].count("printed_source_example"), 0)

    def test_welcoming_and_facing_are_separate_senses(self):
        e = next(x for x in self.rows("entries_verbs_social_20261025.json") if x["id"] == "editorial_verbs_social_20261025_005")
        self.assertEqual(e["source_provenance"]["printed_page"], 47)
        self.assertEqual(e["examples_ar"][0], "اسْتَقْبَلَ الْوَزِيرُ ضُيُوفَهُ فِي الْمَطَارِ.")
        self.assertIn("اتَّجَهَ", e["additional_meanings_ar"][0])
        self.assertNotIn("اسْتِقْدَام", " ".join(e["grammar"]))

    def test_right_middle_keeps_printed_order_and_old_ids(self):
        rows = self.rows(self.name)[2:4]
        self.assertEqual([e["arabic"] for e in rows], ["اِسْتَقْدَمَ", "اِسْتَقْرَأَ"])
        self.assertIn("وَلَا يَسْتَقْدِمُونَ﴾", rows[0]["examples_ar"][1])
        self.assertEqual(rows[1]["example_evidence"].count("printed_source_example"), 2)
        for fn, key, n in [
            ("entries_level3_03_04.json", "l3u03_033", 2),
            ("entries_level3_05_06.json", "l3u06_020", 0),
            ("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_004", 1),
            ("entries_advanced_computing_20261025_b.json", "editorial_computing_20261025_b_029", 0),
        ]:
            e = next(x for x in self.rows(fn) if x["id"] == key)
            self.assertEqual(e["source_provenance"]["printed_page"], 47)
            self.assertEqual(e["example_evidence"].count("printed_source_example"), n)

    def test_right_tail_examples_continue_at_top_left(self):
        rows = self.rows("entries_level3_05_06.json")
        noun, verb = (next(e for e in rows if e["id"] == k) for k in ("l3u06_016", "l3u06_028"))
        self.assertEqual(noun["source_provenance"]["cross_reference"], "اسْتَقْطَبَ")
        self.assertEqual(noun["example_evidence"].count("printed_source_example"), 0)
        self.assertEqual(verb["source_provenance"]["continuation"], {"printed_page": 47, "pdf_page": 51, "column": "left"})
        self.assertEqual(verb["example_evidence"].count("printed_source_example"), 2)
        self.assertTrue(verb["examples_ar"][0].startswith("تَعْمَلُ بَعْضُ الدُّوَلِ"))

    def test_left_opening_distinguishes_polysemy_and_verse_limits(self):
        rows = self.rows(self.name)[4:8]
        self.assertEqual([e["arabic"] for e in rows], ["اِسْتَقَلَّ", "اِسْتَكَانَ", "اِسْتِكْبَارٌ", "اِسْتَكْبَرَ"])
        self.assertEqual(rows[0]["example_evidence"].count("printed_source_example"), 4)
        self.assertEqual(rows[1]["examples_ar"][1], "﴿وَمَا ضَعُفُوا وَمَا اسْتَكَانُوا﴾")
        self.assertIn("ك ي ن", " ".join(rows[1]["grammar"]))
        self.assertEqual(rows[2]["source_provenance"]["cross_reference"], "اسْتَكْبَرَ")
        self.assertEqual(rows[3]["example_evidence"].count("printed_source_example"), 2)
        e = next(x for x in self.rows("entries_level2_11_12.json") if x["id"] == "l2u12_008")
        self.assertEqual(e["source_provenance"]["cross_reference"], "اسْتَقَلَّ")
        self.assertTrue(all(n == "editorial_example_i3rab_reviewed" for n in e["example_evidence"]))

    def test_left_tail_retains_ids_and_separates_sleep_from_posture(self):
        for fn, key, n in [
            ("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_070", 1),
            ("entries_verbs_home_20261025.json", "editorial_verbs_home_20261025_014", 2),
        ]:
            e = next(x for x in self.rows(fn) if x["id"] == key)
            self.assertEqual(e["source_provenance"]["printed_page"], 47)
            self.assertEqual(e["example_evidence"].count("printed_source_example"), n)
        lie = next(x for x in self.rows("entries_verbs_home_20261025.json") if x["id"] == "editorial_verbs_home_20261025_014")
        self.assertIn("وَإِنْ لَمْ يَنَمْ", lie["meaning_ar"])
        self.assertIn("عَلَى قَفَاهُ", lie["examples_ar"][1])
        last = self.rows(self.name)[8]
        self.assertEqual(last["arabic"], "اِسْتَمَاتَ")
        self.assertEqual(last["example_evidence"], ["editorial_example_i3rab_reviewed"] * 2)
