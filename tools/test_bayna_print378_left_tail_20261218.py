import unittest
from unicodedata import normalize

from test_bayna_print377_right_20261218 import item, records


class Print378LeftTail(unittest.TestCase):
    def test_distinct_cross_references_and_existing_ids(self):
        rows = records("entries_bayna_print378_left_tail_20261218.json")
        self.assertEqual([r["arabic"] for r in rows], ["وَشَائِجُ", "وَشَائِحُ", "وَشَائِمُ"])
        self.assertEqual([r["source_provenance"]["printed_cross_reference"] for r in rows],
                         ["وَشِيجَةٌ", "وِشَاحٌ", "وَشِيمَةٌ"])
        means = item("entries_level2_09_10.json", "l2u09_012")
        self.assertEqual(means["book_reference"]["chapter"], 9)
        self.assertFalse(means["book_reference"]["official_end_glossary_checked"])
        self.assertIn(normalize("NFC", "أَيَّ وَسَائِلِ النَّقْلِ تَسْتَخْدِمُ؟"), means["examples_ar"])
        scarf = item("entries_practical_textiles_20261025.json", "editorial_textiles_20261025_031")
        self.assertIn(normalize("NFC", "لَفَّ وِشَاحًا حَوْلَ عُنُقِهِ."), scarf["examples_ar"])
        self.assertIn(normalize("NFC", "تَقَلَّدَتِ الْفَتَاةُ الْوِشَاحَ."), scarf["examples_ar"])
        for row in rows + [means, scarf]:
            p = row["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["print_segment"]), (378, 381, "left_tail"))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
