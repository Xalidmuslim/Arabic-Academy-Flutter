import unittest

from test_bayna_print125_20261213 import all_rows, n


def rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 137]


class Print137Audit(unittest.TestCase):
    def test_exact_printed_headwords_and_columns(self):
        heads = {
            "right": "خَنَقَ خَوَاتِمُ خَوَاطِرُ خَوْخٌ خَوْفٌ خِيَارٌ خَيَالٌ خِيَامٌ خِيَانَةٌ خَيْبَةٌ خَيْرٌ خِيرَةٌ",
            "left": "خَيْلٌ خُيَلَاءُ خَيْمَةٌ",
        }
        records = rows()
        for col, expected in heads.items():
            selected = [e for e in records if e["source_provenance"]["print_column"] == col]
            self.assertEqual({e["source_provenance"]["printed_headword"] for e in selected}, set(map(n, expected.split())))
            for e in selected:
                self.assertEqual(e["source_provenance"]["pdf_page"], 141)
                self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_legacy_ids_and_cross_column_vocalization(self):
        records = {e["id"]: e for e in rows()}
        self.assertIn("l1u9_024", records)
        self.assertIn("ind_noun_education_20261025_062", records)
        self.assertIn("l1u10_007", records)
        head = records["bayna_textbook_v4u05_017"]["source_provenance"]
        self.assertEqual(head["continuation_print_column"], "left")
        self.assertEqual(head["quran_vocalized_form"], n("الْخِيَرَةُ"))
        self.assertEqual(head["printed_headword"], n("خِيرَةٌ"))
        self.assertEqual(records["bayna_textbook_v2u02_024"]["source_provenance"]["cross_reference"], n("خَيْمَةٌ"))
