import unittest

from test_bayna_print125_20261213 import all_rows, n


def right_rows():
    return [
        e for e in all_rows()
        if e.get("source_provenance", {}).get("printed_page") == 141
        and e["source_provenance"].get("print_column") == "right"
    ]


class Print141RightAudit(unittest.TestCase):
    def test_exact_printed_right_column(self):
        expected = "دَرَجَةٌ دَرْسٌ دَرَسَ دَرَّسَ دِرْعٌ دِرْهَمٌ"
        records = right_rows()
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in records}, set(map(n, expected.split())))
        for e in records:
            self.assertEqual(e["source_provenance"]["pdf_page"], 145)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_distinct_grammatical_roles_and_existing_senses(self):
        by_id = {e["id"]: e for e in right_rows()}
        self.assertIn(n("دُرُوسٌ"), by_id["demo8"]["grammar"][0])
        self.assertIn(n("يَدْرُسُ"), by_id["l1u8_026"]["grammar"][0])
        self.assertIn(n("يُدَرِّسُ"), by_id["l1u8_027"]["grammar"][0])
        self.assertIn(n("تَذْكَارِيَّةٌ"), n(by_id["bayna_textbook_v2u08_020"]["meaning_ar"]))
        self.assertNotIn(n("تَذْكَارِيَّةٌ"), by_id["bayna_textbook_v2u08_020"]["source_provenance"]["printed_sense_scope_ar"])
        self.assertIn(n("دَرَاهِمُ"), by_id["bayna_print141_20261213_006"]["grammar"][0])
