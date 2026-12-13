import unittest

from test_bayna_print125_20261213 import all_rows, n


def right_rows():
    return [
        e for e in all_rows()
        if e.get("source_provenance", {}).get("printed_page") == 140
        and e["source_provenance"].get("print_column") == "right"
    ]


class Print140RightAudit(unittest.TestCase):
    def test_exact_printed_right_column(self):
        expected = "دُخَانٌ دَخْلٌ دَخَلَ دَخَّنَ دُخُولٌ دَرَأَ دَرَّاجَةٌ"
        records = right_rows()
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in records}, set(map(n, expected.split())))
        for e in records:
            self.assertEqual(e["source_provenance"]["pdf_page"], 144)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_income_plural_and_the_entry_masdar_remain_distinct(self):
        by_id = {e["id"]: e for e in right_rows()}
        self.assertIn(n("دُخُولٌ"), by_id["bayna_textbook_v4u01_033"]["grammar"][0])
        self.assertIn(n("مَصْدَرٌ"), by_id["l1u13_022"]["grammar"][0])
        self.assertEqual(by_id["l1u13_022"]["source_provenance"]["cross_reference"], n("دَخَلَ"))
        self.assertIn(n("يَدْرَأُ"), by_id["bayna_print140_20261213_006"]["grammar"][0])
