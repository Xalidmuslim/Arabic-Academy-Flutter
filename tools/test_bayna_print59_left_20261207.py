"""Left column witnesses: actual source, homograph distinction, and stable ID."""
import unittest
from tools.test_bayna_print56_open_20261207 import read
class Print59Left(unittest.TestCase):
    def test_headwords_and_evidence(self):
        a=read("entries_bayna_print59_20261207.json")["entries"][7:10]
        self.assertEqual([r["arabic"] for r in a],["اِنْخِفَاضٌ","اِنْدَاحَ","اِنْدَلَعَ"])
        self.assertEqual([r["example_evidence"].count("printed_source_example") for r in a],[0,1,2])
        old=next(e for e in read("entries_verbs_nature_20261025.json")["entries"] if e["id"]=="editorial_verbs_nature_20261025_056")
        self.assertEqual(old["visual_verification"]["printed_page"],59)
        self.assertIn("اِنْخَفَضَتْ دَرَجَةُ الْحَرَارَةِ لَيْلًا.",old["examples_ar"])
        self.assertEqual(old["example_evidence"].count("printed_source_example"),3)
