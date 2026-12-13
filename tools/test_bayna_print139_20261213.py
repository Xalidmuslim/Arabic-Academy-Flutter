import unittest

from test_bayna_print125_20261213 import all_rows, n


def right_rows():
    return [
        e for e in all_rows()
        if e.get("source_provenance", {}).get("printed_page") == 139
        and e["source_provenance"]["print_column"] == "right"
    ]


class Print139RightAudit(unittest.TestCase):
    def test_exact_printed_right_column(self):
        expected = "دَافِئٌ دَافَعَ دَافِعٌ دَافِقٌ دَالٌّ دَانَ دَانٍ دَاهَنَ دَاهِيَةٌ دَاوَمَ"
        records = right_rows()
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in records}, set(map(n, expected.split())))
        for e in records:
            self.assertEqual(e["source_provenance"]["pdf_page"], 143)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_homographs_and_the_direction_of_the_printed_loan(self):
        by_id = {e["id"]: e for e in right_rows()}
        self.assertIn(n("هُوَ الْمُقْرِضُ"), by_id["bayna_print139_20261213_006"]["usage_note_ar"])
        self.assertIn(n("دَنَا يَدْنُو"), by_id["bayna_textbook_v3u16_027"]["grammar"][0])
        self.assertIn(n("الْفَرَّاءُ"), by_id["bayna_print139_20261213_004"]["usage_note_ar"])
        self.assertIn(n("الزَّجَّاجُ"), by_id["bayna_print139_20261213_004"]["usage_note_ar"])
        self.assertIn("printed_source_example", by_id["l2u14_037"]["example_evidence"])
