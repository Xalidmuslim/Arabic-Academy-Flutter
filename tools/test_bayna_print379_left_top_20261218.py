import unittest
from unicodedata import normalize

from test_bayna_print377_right_20261218 import records


class Print379LeftTop(unittest.TestCase):
    def test_distinct_plural_forms_and_printed_examples(self):
        rows = records("entries_bayna_print379_left_top_20261218.json")
        self.assertEqual([r["arabic"] for r in rows],
                         ["وِشَامٌ", "وِشَايَةٌ", "وَشْمٌ", "وُشُومٌ", "وَشَى", "وَشِيجَةٌ"])
        self.assertEqual([rows[i]["source_provenance"]["printed_cross_reference"] for i in (0,3)],
                         ["وَشْمٌ", "وَشْمٌ"])
        self.assertIn("مَا هَذَا الْوَشْمُ فِي يَدِكَ؟", rows[2]["examples_ar"])
        self.assertIn(normalize("NFC", "هَذِهِ وِشَايَةٌ فَلَا تُصَدِّقْهَا."), rows[1]["examples_ar"])
        self.assertIn("وَشَتْ ثَوْبَهَا قَبْلَ زِفَافِهَا.", rows[4]["examples_ar"])
        self.assertIn("بَيْنِي وَبَيْنَ سَعِيدٍ وَشِيجَةٌ.", rows[5]["examples_ar"])
        for row in rows:
            p = row["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (379,382,"left"))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
