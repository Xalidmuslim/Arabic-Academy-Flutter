import unittest

from test_bayna_print125_20261213 import all_rows, n


def rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 131]


class Print131Audit(unittest.TestCase):
    def test_exact_verified_headwords_and_columns(self):
        heads = {
            "right": "خَرَّ خُرَافَةٌ خَرَجَ خَرَّجَ خَرْسَاءُ خِرَقٌ خِرْقَةٌ",
            "left": "خُرُوجٌ خَرُوفٌ خَرِيطَةٌ خَرِيفٌ خَزَائِنُ خَزَّانٌ خَزَّنَ خَزِينَةٌ خَسَارَةٌ خَسِرَ",
        }
        records = rows()
        for col, expected in heads.items():
            selected = [e for e in records if e["source_provenance"]["print_column"] == col]
            self.assertEqual({e["source_provenance"]["printed_headword"] for e in selected}, set(map(n, expected.split())))
            for e in selected:
                self.assertEqual(e["source_provenance"]["pdf_page"], 135)
                self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_existing_ids_and_distinctions(self):
        records = {e["id"]: e for e in rows()}
        self.assertIn(n("اُخْرُجْ"), " ".join(records["demo29"]["grammar"]))
        self.assertIn(n("أَدَاةُ النَّفْيِ"), records["bayna_textbook_v4u08_025"]["usage_note_ar"])
        self.assertIn(n("خِرَقٌ"), " ".join(records["bayna_textbook_v4u13_018"]["grammar"]))
        self.assertEqual(records["l1u13_023"]["source_provenance"]["cross_reference"], n("خَرَجَ"))
        self.assertIn(n("يَخْسَرُ"), " ".join(records["l2u02_030"]["grammar"]))
