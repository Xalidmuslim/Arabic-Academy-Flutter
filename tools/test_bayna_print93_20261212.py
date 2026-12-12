import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed93Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_boundary_and_textbook_link(self):
        f = "entries_bayna_print93_20261212.json"
        search, disguise_noun, deter = [get(f, f"bayna_print93_20261212_{i:03d}") for i in (1, 2, 4)]
        disguise = get("entries_bayna_textbook_v4u09_20261211.json", "bayna_textbook_v4u09_018")
        for r in [search, disguise_noun, disguise, deter]:
            p = r["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (93, 97))
        for r, verb in zip([search, disguise_noun, deter], ["نَقَّرَ", "تَنَكَّرَ", "نَكَّلَ"]):
            self.assertEqual(r["source_provenance"]["cross_reference"], N(verb))
            self.assertNotIn("printed_source_example", r["example_evidence"])
        self.assertEqual(disguise["example_evidence"][:2], ["printed_source_example"] * 2)
        self.assertEqual(disguise["book_references"][0]["printed_glossary_position"], 18)
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_right_middle_distinguishes_existing_lemmata_and_printed_hadith(self):
        f = "entries_bayna_print93_20261212.json"
        sigh = get(f, "bayna_print93_20261212_006")
        gift = get(f, "bayna_print93_20261212_008")
        develop = get("entries_level4_draft_03_04.json", "l4draft04_018")
        verb = get("entries_verbs_home_20261025.json", "editorial_verbs_home_20261025_024")
        for r in [sigh, gift, develop, verb]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (93, 97))
        self.assertEqual(sigh["source_provenance"]["cross_reference"], N("تَنَهَّدَ"))
        self.assertEqual(develop["source_provenance"]["cross_reference"], N("نَمَّى"))
        self.assertEqual(len(develop["book_references"]), 2)
        self.assertEqual(verb["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"])
        self.assertEqual(gift["examples_ar"][-1], N("تَهَادَوْا تَحَابُّوا"))
        self.assertEqual(gift["source_provenance"]["hadith_reference"], "al_adab_al_mufrad_594")

    def test_right_9_to_12_preserve_reading_distinctions_and_the_ayah(self):
        f = "entries_bayna_print93_20261212.json"
        tumble, rush = [get(f, f"bayna_print93_20261212_{i:03d}") for i in (9,10)]
        pray = get("entries_bayna_textbook_v3u02_20261210.json", "bayna_textbook_v3u02_016")
        spell = get("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_044")
        for r in [tumble, rush, pray, spell]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (93, 97))
        self.assertIn(N("الْفَرَاشُ"), tumble["examples_ar"][0])
        self.assertIn(N("الْفِرَاشِ"), rush["collocations"][1])
        self.assertEqual(pray["source_provenance"]["quran_reference"], "17:79")
        self.assertEqual(pray["examples_ar"][1], N("وَمِنَ اللَّيْلِ فَتَهَجَّدْ بِهِ نَافِلَةً لَكَ عَسَى أَنْ يَبْعَثَكَ رَبُّكَ مَقَامًا مَحْمُودًا"))
        self.assertEqual(pray["book_references"][0]["printed_glossary_position"], 16)
        self.assertEqual(spell["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])

    def test_right_ending_and_left_opening_do_not_merge_noun_and_verb(self):
        f = "entries_bayna_print93_20261212.json"
        threat, evade, evasion, mock = [get(f, f"bayna_print93_20261212_{i:03d}") for i in (13,14,15,16)]
        for r in [threat, evade, evasion, mock]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (93, 97))
        self.assertEqual(threat["source_provenance"]["cross_reference"], N("هَدَّدَ"))
        self.assertEqual(evasion["source_provenance"]["cross_reference"], evade["arabic"])
        self.assertNotEqual(evasion["arabic"], evade["arabic"])
        self.assertIn(N("الْمَدِينُ"), evade["examples_ar"][0])
        self.assertEqual(evade["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(mock["examples_ar"], [N("لَمْ يَعْرِفِ الْجَوَابَ فَتَهَكَّمَ بِهِ أَصْحَابُهُ.")])

    def test_left_3_and_4_preserve_the_printed_plural_and_existing_example(self):
        glow = get("entries_bayna_print93_20261212.json", "bayna_print93_20261212_017")
        congrat = get("entries_daily_society_20261025.json", "editorial_daily_society_20261025_014")
        for r in (glow, congrat):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (93, 97))
        self.assertEqual(congrat["source_provenance"]["printed_plural"], N("تَهَانِي"))
        self.assertEqual(congrat["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        self.assertIn(N("تَهَانٍ"), congrat["grammar"][0])

    def test_left_5_to_8_keep_hamza_and_the_separate_broken_plural(self):
        f = "entries_bayna_print93_20261212.json"
        ready, wary, twin, twins = [get(f, f"bayna_print93_20261212_{i:03d}") for i in (19,20,21,22)]
        for r in (ready, wary, twin, twins):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (93, 97))
        self.assertIn(N("تَهَيُّؤٌ"), ready["grammar"][0])
        self.assertEqual(twin["source_provenance"]["printed_plural"], twins["arabic"])
        self.assertEqual(twins["source_provenance"]["cross_reference"], twin["arabic"])
        self.assertNotIn("printed_source_example", twins["example_evidence"])
        self.assertIn(N("هَذَيْنِ التَّوْأَمَيْنِ"), twin["examples_ar"][0])

    def test_left_9_to_12_distinguish_verb_and_masdar_and_limit_the_ayah(self):
        f = "entries_bayna_print93_20261212.json"
        succession, succeed, disappear, balance = [get(f, f"bayna_print93_20261212_{i:03d}") for i in (23,24,25,26)]
        for r in (succession, succeed, disappear, balance):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (93, 97))
        self.assertEqual(succession["source_provenance"]["cross_reference"], succeed["arabic"])
        self.assertNotEqual(succession["arabic"], succeed["arabic"])
        self.assertEqual(disappear["source_provenance"]["quran_reference"], "16:59")
        self.assertEqual(disappear["examples_ar"][1], N("يَتَوَارَى مِنَ الْقَوْمِ مِنْ سُوءِ مَا بُشِّرَ بِهِ"))
        self.assertIn(N("تَوَازُنٌ اقْتِصَادِيٌّ"), balance["examples_ar"][0])

    def test_left_closing_keeps_prior_study_ids_and_does_not_replace_printed_hadith(self):
        humility = get("entries_level3_09_10.json", "l3u09_020")
        humble = get("entries_level3_09_10.json", "l3u09_030")
        agree = get("entries_bayna_print93_20261212.json", "bayna_print93_20261212_029")
        for r in (humility, humble, agree):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (93, 97))
        self.assertEqual(humility["source_provenance"]["cross_reference"], humble["arabic"])
        self.assertEqual(len(humility["book_references"]), 2)
        self.assertNotEqual(humility["arabic"], humble["arabic"])
        self.assertEqual(humble["examples_ar"][0], N("مَنْ تَوَاضَعَ لِلَّهِ رَفَعَهُ اللَّهُ"))
        self.assertEqual(humble["source_provenance"]["hadith_parallel_reference"], "sahih_muslim_2588_parallel_wording")
        self.assertEqual(humble["example_evidence"], ["printed_source_example"] * 3 + ["editorial_example_i3rab_reviewed"])
        self.assertEqual(agree["arabic"], N("تَوَاطَأَ"))
