import unittest

from test_bayna_print125_20261213 import all_rows, n


def positions():
    return {e["source_provenance"]["printed_headword"]:e for e in all_rows()
            if e.get("source_provenance", {}).get("printed_page") == 129
            and e["source_provenance"].get("print_column") == "right"}


class Print129RightFirstFourTest(unittest.TestCase):
    def test_exact_headwords_and_existing_ids(self):
        rows = positions()
        heads = set(map(n, "خَافَ خَافِتٌ خَالٌ خَالٍ خَالِدٌ خَالِصٌ خَالَطَ خَالَفَ".split()))
        self.assertEqual(heads, set(rows))
        for h in heads:
            e = rows[h]
            self.assertEqual(e["source_provenance"]["pdf_page"], 133)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))
        self.assertEqual(rows[n("خَالٌ")]["id"], "l1u2_014")
        self.assertEqual(rows[n("خَالٍ")]["id"], "ind_adjective_context_20261025_037")
        self.assertFalse(rows[n("خَالٌ")]["visual_verification"]["editorial_case_ending_not_printed"])
        self.assertFalse(rows[n("خَالٍ")]["visual_verification"]["editorial_case_ending_not_printed"])

    def test_homographs_and_print_examples_stay_distinct(self):
        rows = positions()
        self.assertIn(n("الْأُمِّ"), rows[n("خَالٌ")]["meaning_ar"])
        self.assertIn(n("سَالِفٌ"), " ".join(rows[n("خَالٍ")]["additional_meanings_ar"]))
        self.assertEqual(rows[n("خَالٍ")]["source_provenance"]["quran_reference"], "69:24")
        self.assertEqual(rows[n("خَافَ")]["source_provenance"]["quran_reference"], "55:46; 4:128")
        self.assertIn(n("سَاطِعٌ"), " ".join(rows[n("خَافِتٌ")]["antonyms"]))
