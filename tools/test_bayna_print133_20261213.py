import unittest

from test_bayna_print125_20261213 import all_rows, n


def rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 133]


class Print133Audit(unittest.TestCase):
    def test_exact_verified_headwords_and_columns(self):
        heads = {
            "right": "خَضْرَاءُ خُضَرِيٌّ خَضَعَ خَطٌّ",
            "left": "خَطَأٌ خِطَابٌ خَطَابَةٌ خَطَبَ خُطْبَةٌ خُطَّةٌ",
        }
        records = rows()
        for col, expected in heads.items():
            selected = [e for e in records if e["source_provenance"]["print_column"] == col]
            self.assertEqual({e["source_provenance"]["printed_headword"] for e in selected}, set(map(n, expected.split())))
            for e in selected:
                self.assertEqual(e["source_provenance"]["pdf_page"], 137)
                self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_legacy_ids_and_the_sermon_proposal_distinction(self):
        records = {e["id"]: e for e in rows()}
        self.assertIn(n("خِطْبَةٌ"), " ".join(records["l2u03_034"]["grammar"]))
        self.assertEqual(records["bayna_textbook_v4u14_015"]["source_provenance"]["cross_reference"], n("خَطَبَ"))
        self.assertNotIn("l2u03_004", records)
        self.assertTrue(records["l1u6_029"]["visual_verification"]["editorial_case_ending_not_printed"])
        self.assertEqual(records["l1u12_009"]["source_provenance"]["continuation_print_column"], "left")
