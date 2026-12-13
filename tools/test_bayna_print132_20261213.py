import unittest

from test_bayna_print125_20261213 import all_rows, n


def rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 132]


class Print132Audit(unittest.TestCase):
    def test_exact_verified_headwords_and_columns(self):
        heads = {
            "right": "خَشَبٌ خَشَبَةٌ خَشَعَ خَشِنٌ خُشُوعٌ خُشُونَةٌ خَشِيَ خَشْيَةٌ خَصَّ",
            "left": "خَصَائِصُ خِصَالٌ خَصَّصَ خَصْمٌ خُصُوصٌ خُصُومٌ خُضَرٌ خَضْرَاوَاتٌ",
        }
        records = rows()
        for col, expected in heads.items():
            selected = [e for e in records if e["source_provenance"]["print_column"] == col]
            self.assertEqual({e["source_provenance"]["printed_headword"] for e in selected}, set(map(n, expected.split())))
            for e in selected:
                self.assertEqual(e["source_provenance"]["pdf_page"], 136)
                self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_wood_vowels_and_market_homograph_are_distinct(self):
        records = {e["id"]: e for e in rows()}
        self.assertIn(n("خُشْبٌ"), " ".join(records["bayna_print132_20261213_001"]["grammar"]))
        opponent = records["l4u10_008"]
        self.assertEqual(opponent["source_provenance"]["evidence_scope"], "printed_adversary_sense_only_preserving_prior_commercial_sense")
        self.assertIn(n("السِّعْرِ"), opponent["meaning_ar"])
        self.assertNotIn("ind_noun_commerce_20261026_029", records)
        self.assertEqual(records["bayna_textbook_v1u15_019"]["source_provenance"]["paired_headword"], n("خُضَرٌ"))
        self.assertNotIn("l2u01_027", records)
