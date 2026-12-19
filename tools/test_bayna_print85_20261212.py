import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"

def N(text):
    return normalize("NFC", text)

def get(file, ident):
    return next(row for row in json.loads((D / file).read_text())["entries"] if row["id"] == ident)

class Printed85Test(unittest.TestCase):
    def test_new_page_is_registered_in_the_runtime_corpus(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        self.assertIn("assets/data/entries_bayna_print85_20261212.json", manifest["files"])

    def test_right_opening_preserves_articles_and_citation_boundary(self):
        spread = get("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_092")
        absent = get("entries.json", "l1u15_024")
        change = get("entries_bayna_textbook_v2u03_20261210.json", "bayna_textbook_v2u03_014")
        noun = get("entries_bayna_print85_20261212.json", "bayna_print85_20261212_004")
        for r in [spread, absent, change, noun]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (85, 89))
        self.assertEqual(spread["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"])
        self.assertEqual(absent["examples_ar"][0], N("حَضَرَ كُلُّ الطُّلَّابِ، وَمَا تَغَيَّبَ مِنْهُمْ إِلَّا فَيْصَلٌ."))
        self.assertEqual(change["examples_ar"][2], N("وَأَنْهَارٌ مِنْ لَبَنٍ لَمْ يَتَغَيَّرْ طَعْمُهُ"))
        self.assertEqual(change["source_provenance"]["quran_reference"], "47:15")
        self.assertEqual(noun["source_provenance"]["cross_reference"], N("غَيَّرَ"))
        self.assertEqual(noun["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertTrue(absent["book_references"])
        self.assertTrue(change["book_references"])

    def test_right_middle_distinguishes_optimism_apple_and_avoidance(self):
        hope = get("entries_bayna_print85_20261212.json", "bayna_print85_20261212_005")
        optimism = get("entries_bayna_textbook_v3u06_20261210.json", "bayna_textbook_v3u06_016")
        apples = get("entries_bayna_print85_20261212.json", "bayna_print85_20261212_007")
        avoid = get("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_013")
        self.assertEqual(hope["example_evidence"], ["printed_source_example"] * 3)
        self.assertEqual(optimism["source_provenance"]["cross_reference"], N("تَفَاءَلَ"))
        self.assertEqual(apples["source_provenance"]["printed_illustration"], "fruit_identifying_image")
        self.assertEqual(apples["antonyms"], [])
        self.assertEqual(avoid["examples_ar"][1], N("تَفَادَى الْعَدُوُّ دُخُولَ الْمَدِينَةِ خَوْفًا مِنَ الشَّعْبِ."))
        self.assertTrue(avoid["book_references"])

    def test_right_ending_keeps_existing_ids_and_cross_column_example(self):
        trivial = get("entries_bayna_textbook_v3u08_20261210.json", "bayna_textbook_v3u08_014")
        noun = get("entries.json", "l2u03_015")
        verb = get("entries.json", "l2u03_035")
        differ = get("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_034")
        for r in [trivial, noun, verb, differ]:
            self.assertEqual(r["source_provenance"]["printed_page"], 85)
            self.assertTrue(r["book_references"])
        self.assertEqual(noun["source_provenance"]["cross_reference"], N("تَفَاهَمَ"))
        self.assertEqual(differ["examples_ar"][:2], list(map(N, [
            "يَتَفَاوَتُ الطُّلَّابُ فِي تَحْصِيلِهِمْ لِلْعِلْمِ.",
            "مَا تَرَى فِي خَلْقِ الرَّحْمَنِ مِنْ تَفَاوُتٍ",
        ])))
        self.assertEqual(differ["source_provenance"]["quran_reference"], "67:3")
        self.assertTrue(differ["source_provenance"]["examples_continue_in_left_column"])

    def test_left_opening_preserves_the_four_headers_after_the_carryover(self):
        negotiate = get("entries_bayna_print85_20261212.json", "bayna_print85_20261212_013")
        blossom = get("entries_bayna_print85_20261212.json", "bayna_print85_20261212_014")
        surge = get("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_091")
        make_surge = get("entries_bayna_textbook_v4u15_20261212.json", "bayna_textbook_v4u15_006")
        self.assertEqual(negotiate["examples_ar"][1], N("تَفَاوَضَ مَنْدُوبَا الشَّرِكَتَيْنِ، دُونَ أَنْ يَصِلَا إِلَى حَلٍّ."))
        self.assertEqual(blossom["examples_ar"][0], N("فِي أَيِّ فَصْلٍ مِنْ فُصُولِ السَّنَةِ تَتَفَتَّحُ الْأَزْهَارُ؟"))
        self.assertEqual(surge["examples_ar"][0], N("تَفَجَّرَ الْمَاءُ مِنْ بِئْرِ زَمْزَمَ."))
        self.assertEqual(surge["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"])
        self.assertEqual(make_surge["source_provenance"]["cross_reference"], N("فَجَّرَ"))
        self.assertNotIn("printed_source_example", make_surge["example_evidence"])
        self.assertTrue(make_surge["book_references"])

    def test_left_middle_preserves_the_full_ayah_and_the_textbook_sense(self):
        observe = get("entries_bayna_print85_20261212.json", "bayna_print85_20261212_017")
        devote = get("entries_bayna_print85_20261212.json", "bayna_print85_20261212_018")
        disperse = get("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_025")
        negligence = get("entries_bayna_print85_20261212.json", "bayna_print85_20261212_020")
        self.assertEqual(observe["examples_ar"][0], N("لِمَاذَا تَتَفَرَّسُ فِي وَجْهِي؟"))
        self.assertEqual(devote["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(disperse["examples_ar"][1], N("وَيَوْمَ تَقُومُ السَّاعَةُ يَوْمَئِذٍ يَتَفَرَّقُونَ"))
        self.assertEqual(disperse["source_provenance"]["quran_reference"], "30:14")
        self.assertEqual(disperse["book_references"][0]["printed_lesson_page"], 259)
        self.assertEqual(negligence["source_provenance"]["cross_reference"], N("فَرَّطَ"))
        self.assertEqual(negligence["example_evidence"], ["editorial_example_i3rab_reviewed"])

    def test_left_ending_keeps_three_editorial_only_cross_references_and_both_invitation_senses(self):
        separate = get("entries_bayna_print85_20261212.json", "bayna_print85_20261212_021")
        explain = get("entries_level3_01_02.json", "l3u01_022")
        detail = get("entries_level3_15_16.json", "l3u16_012")
        give = get("entries.json", "l1u3_035")
        for r, ref in [(separate, "فَرَّقَ"), (explain, "فَسَّرَ"), (detail, "فَصَّلَ")]:
            self.assertEqual(r["source_provenance"]["cross_reference"], N(ref))
            self.assertNotIn("printed_source_example", r["example_evidence"])
        witnesses = dict(zip(give["examples_ar"], give["example_evidence"], strict=True))
        self.assertEqual(witnesses[N("تَفَضَّلَ مُحَمَّدٌ عَلَى الْفُقَرَاءِ بِجُزْءٍ مِنْ مَالِهِ.")], "printed_source_example")
        self.assertEqual(witnesses[N("تَفَضَّلْ، اُدْخُلْ.")], "textbook_source_example")
        for r in [explain, detail, give]:
            self.assertTrue(r["book_references"])
