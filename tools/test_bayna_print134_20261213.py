import unittest

from test_bayna_print125_20261213 import all_rows, n


def rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 134]


class Print134Audit(unittest.TestCase):
    def test_exact_verified_headwords_and_columns(self):
        heads = {
            "right": "خَطَرٌ خَطَّطَ خَطِفَ خُطْوَةٌ خُطُوطٌ خَطِيئَةٌ خَطِيبٌ خَطِيرٌ خَفَّ",
            "left": "خُفٌّ خُفَّاشٌ خَفَّضَ خَفَضَ خَفْضٌ خَفَّفَ خَفَقَ خَفْقَةٌ خَفِيَ خَفِيفٌ",
        }
        records = rows()
        for col, expected in heads.items():
            selected = [e for e in records if e["source_provenance"]["print_column"] == col]
            self.assertEqual({e["source_provenance"]["printed_headword"] for e in selected}, set(map(n, expected.split())))
            for e in selected:
                self.assertEqual(e["source_provenance"]["pdf_page"], 138)
                self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_three_distinct_lowering_and_lightening_verbs_and_scope(self):
        records = {e["id"]: e for e in rows()}
        self.assertIn(n("تَخْفِيضٌ"), records["bayna_print134_20261213_012"]["grammar"][0])
        self.assertIn(n("خَفْضٌ"), records["editorial_verbs_home_20261025_060"]["grammar"][0])
        self.assertIn(n("تَخْفِيفٌ"), records["bayna_textbook_v3u16_026"]["grammar"][0])
        self.assertIn(n("إِمْكَانِ الضَّرَرِ"), records["l2u15_019"]["source_provenance"]["printed_sense_scope_ar"])
        self.assertEqual(records["bayna_textbook_v1u13_013"]["source_provenance"]["cross_reference"], n("خَطٌّ"))
        self.assertNotIn("ind_adjective_context_20261025_041", records)
