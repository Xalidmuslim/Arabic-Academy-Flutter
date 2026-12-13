import unittest

from test_bayna_print125_20261213 import all_rows, n


def rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 138]


class Print138Audit(unittest.TestCase):
    def test_exact_printed_headwords_and_columns(self):
        heads = {
            "right": "دَاءٌ دَائِرَةٌ دَائِمًا دَابَّةٌ دَاخِلٌ",
            "left": "دَارَ دَارٌ دَارِسٌ دَاعٍ دَاعَبَ",
        }
        records = rows()
        for col, expected in heads.items():
            selected = [e for e in records if e["source_provenance"]["print_column"] == col]
            self.assertEqual({e["source_provenance"]["printed_headword"] for e in selected}, set(map(n, expected.split())))
            for e in selected:
                self.assertEqual(e["source_provenance"]["pdf_page"], 142)
                self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_derived_form_and_old_scopes_stay_distinct(self):
        records = {e["id"]: e for e in rows()}
        self.assertEqual(records["editorial_verbs_nature_20261025_018"]["source_provenance"]["printed_derived_example_only"], n("أَدَارَ"))
        self.assertEqual(records["bayna_print138_20261213_005"]["source_provenance"]["continuation_print_column"], "left")
        self.assertEqual(records["bayna_print138_20261213_007"]["arabic"], n("دَارٌ"))
        self.assertIn(n("الدَّائِرَةُ الْكَهْرَبَائِيَّةُ"), records["l2u16_030"]["source_provenance"]["printed_sense_scope_ar"])
        self.assertIn(n("السَّامَ"), records["bayna_textbook_v3u04_021"]["source_provenance"]["printed_witness_note_ar"])
        self.assertIn("printed_source_example", records["bayna_textbook_v4u02_034"]["example_evidence"])
