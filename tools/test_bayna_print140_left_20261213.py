import unittest

from test_bayna_print125_20261213 import all_rows, n


def left_rows():
    return [
        e for e in all_rows()
        if e.get("source_provenance", {}).get("printed_page") == 140
        and e["source_provenance"].get("print_column") == "left"
    ]


class Print140LeftAudit(unittest.TestCase):
    def test_exact_printed_left_column(self):
        expected = "دِرَاسَةٌ دَرَاهِمُ دَرَّبَ دِرَّةٌ دُرَّةٌ دُرْجٌ دَرَجٌ دَرَجَ"
        records = left_rows()
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in records}, set(map(n, expected.split())))
        for e in records:
            self.assertEqual(e["source_provenance"]["pdf_page"], 144)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_homographs_and_quranic_adjective(self):
        by_id = {e["id"]: e for e in left_rows()}
        self.assertIn(n("دِرَرٌ"), by_id["bayna_print140_20261213_011"]["grammar"][0])
        self.assertIn(n("دُرَرٌ"), by_id["bayna_textbook_v3u09_026"]["grammar"][0])
        self.assertIn(n("دُرِّيٌّ"), by_id["bayna_textbook_v3u09_026"]["usage_note_ar"])
        self.assertIn(n("أَدْرَاجٌ"), by_id["bayna_print140_20261213_013"]["grammar"][0])
        self.assertIn(n("يَدْرُجُ"), by_id["bayna_print140_20261213_015"]["grammar"][0])
