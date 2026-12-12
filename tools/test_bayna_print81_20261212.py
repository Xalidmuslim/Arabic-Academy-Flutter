import json
from pathlib import Path
import unittest
import unicodedata

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class Printed81Test(unittest.TestCase):
    def test_right_opening_preserves_the_textbook_id_and_the_precise_citations(self):
        rows = json.loads((D / "entries_bayna_print81_20261212.json").read_text())["entries"]
        self.assertEqual(
            [x["arabic"] for x in rows[:4]],
            list(map(N, ["تَزَوَّدَ", "تَسَاءَلَ", "تَسَتَّرَ", "تَسَحَّرَ"])),
        )
        for row in rows:
            src = row["source_provenance"]
            self.assertEqual((src["printed_page"], src["pdf_page"]), (81, 85))
        self.assertEqual(rows[0]["examples_ar"][-1], N("﴿وَتَزَوَّدُوا فَإِنَّ خَيْرَ الزَّادِ التَّقْوَى﴾"))
        self.assertEqual(rows[1]["examples_ar"][-1], N("﴿عَمَّ يَتَسَاءَلُونَ﴾"))
        self.assertEqual(rows[3]["source_provenance"]["hadith_examples_status"], "printed_excerpt_verified_against_bukhari_1923")
        base = json.loads((D / "entries.json").read_text())["entries"]
        row = next(r for r in base if r["id"] == "l1u11_020")
        self.assertTrue(row["book_references"])
        self.assertEqual(row["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"])
        self.assertIn("https://sunnah.com/abudawud:2050", row["sources"])

    def test_right_ending_keeps_cross_references_and_both_printed_number_forms(self):
        for file, entry_id, cross_ref in [
            ("entries_bayna_textbook_v4u13_20261212.json", "bayna_textbook_v4u13_015", "سَخَّرَ"),
            ("entries_daily_food_20261025.json", "editorial_daily_food_20261025_019", "سَخَّنَ"),
        ]:
            with self.subTest(entry_id=entry_id):
                row = next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
                self.assertEqual(row["source_provenance"]["cross_reference"], N(cross_ref))
                self.assertNotIn("printed_source_example", row["example_evidence"])
        rows = json.loads((D / "entries_bayna_print81_20261212.json").read_text())["entries"]
        nine = rows[4]
        self.assertEqual(nine["arabic"], N("تِسْعٌ"))
        self.assertEqual(nine["examples_ar"], list(map(N, [
            "﴿وَلَقَدْ آتَيْنَا مُوسَى تِسْعَ آيَاتٍ﴾",
            "﴿وَكَانَ فِي الْمَدِينَةِ تِسْعَةُ رَهْطٍ يُفْسِدُونَ فِي الْأَرْضِ﴾",
        ])))
        self.assertEqual(nine["synonyms"], [])
        self.assertEqual(nine["antonyms"], [])

    def test_left_opening_distinguishes_fixed_compound_and_declined_decade(self):
        for file, entry_id, excerpt in [
            ("entries_bayna_textbook_v1u14_20261209.json", "bayna_textbook_v1u14_007", "﴿عَلَيْهَا تِسْعَةَ عَشَرَ﴾"),
            ("entries_bayna_textbook_v1u15_20261209.json", "bayna_textbook_v1u15_014", "﴿إِنَّ هَذَا أَخِي لَهُ تِسْعٌ وَتِسْعُونَ نَعْجَةً وَلِيَ نَعْجَةٌ وَاحِدَةٌ﴾"),
        ]:
            with self.subTest(entry_id=entry_id):
                row = next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
                self.assertEqual(row["examples_ar"][0], N(excerpt))
                self.assertEqual(row["example_evidence"], ["printed_source_example"] + ["editorial_example_i3rab_reviewed"] * 2)
                self.assertTrue(row["book_references"])
        rows = json.loads((D / "entries_bayna_print81_20261212.json").read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows[5:7]], list(map(N, ["تَسَكَّعَ", "تَسَلَّلَ"])))
        self.assertEqual(rows[6]["examples_ar"][0], N("﴿قَدْ يَعْلَمُ اللَّهُ الَّذِينَ يَتَسَلَّلُونَ مِنْكُمْ لِوَاذًا﴾"))

    def test_left_middle_preserves_poisoning_noun_and_verb_as_distinct_entries(self):
        rows = json.loads((D / "entries_bayna_print81_20261212.json").read_text())["entries"]
        enjoy, affected = rows[7:9]
        self.assertEqual((enjoy["arabic"], affected["arabic"]), (N("تَسَلَّى"), N("تَسَمَّمَ")))
        self.assertIn(N("مَنْ شَرِبَ مِنْهُ"), affected["examples_ar"][0])
        for file, entry_id, cross_ref in [
            ("entries_rights_procedures_20261025.json", "editorial_procedures_20261025_014", "سَلَّمَ"),
            ("entries_bayna_textbook_v2u10_20261210.json", "bayna_textbook_v2u10_013", "تَسَمَّمَ"),
            ("entries_bayna_textbook_v3u05_20261210.json", "bayna_textbook_v3u05_010", "سَمَّى"),
        ]:
            with self.subTest(entry_id=entry_id):
                row = next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
                self.assertEqual(row["source_provenance"]["cross_reference"], N(cross_ref))
                self.assertNotIn("printed_source_example", row["example_evidence"])

    def test_left_ending_keeps_citations_and_continuation_across_pages(self):
        rows = json.loads((D / "entries_bayna_print81_20261212.json").read_text())["entries"]
        flow, pessimism = rows[9:11]
        self.assertEqual(flow["source_provenance"]["cross_reference"], N("سَيَّرَ"))
        self.assertEqual(flow["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(pessimism["arabic"], N("تَشَاءَمَ"))
        self.assertEqual(pessimism["examples_ar"], list(map(N, [
            "كَانَ الْعَرَبُ الْأَقْدَمُونَ يَتَشَاءَمُونَ إِذَا رَأَوُا الْغُرَابَ.",
            "لَا تَتَشَاءَمْ بَلْ تَفَاءَلْ.",
        ])))
        self.assertEqual(pessimism["source_provenance"]["examples_continue_on_printed_page"], 82)
        self.assertEqual(pessimism["source_provenance"]["examples_continue_on_pdf_page"], 86)
        self.assertEqual(pessimism["example_evidence"], ["printed_source_example"] * 2)
        for file, entry_id in [
            ("entries_bayna_textbook_v2u06_20261210.json", "bayna_textbook_v2u06_018"),
            ("entries_level4_draft_05_06.json", "l4draft06_018"),
        ]:
            with self.subTest(entry_id=entry_id):
                row = next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
                self.assertEqual(row["source_provenance"]["printed_page"], 81)
                self.assertTrue(row["book_references"])
