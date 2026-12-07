"""Page 58: preserve old IDs, separate the book's cross-references from examples."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Print58RightMidTest(unittest.TestCase):
    def test_new_regular_family_has_checked_examples(self):
        a=read("entries_bayna_print58_20261207.json")["entries"][4:6]
        self.assertEqual([r["arabic"] for r in a],["اِنْتِظَامٌ","اِنْتَظَمَ"])
        self.assertEqual(a[0]["source_provenance"]["cross_reference"],"اِنْتَظَمَ")
        self.assertEqual(a[1]["example_evidence"].count("printed_source_example"),2)

    def test_wait_entries_keep_stable_ids_and_evidence(self):
        for path,i,n in (("entries_daily_travel_20261025.json","editorial_daily_travel_20261025_062",0),("entries.json","l1u6_019",3)):
            a=next(r for r in read(path)["entries"] if r["id"]==i)
            self.assertEqual(a["source_provenance"]["printed_page"],58)
            self.assertEqual(a["source_provenance"]["pdf_page"],62)
            self.assertEqual(a["example_evidence"].count("printed_source_example"),n)
        self.assertIn("اِنْتَظَرْتُ صَدِيقِي عِنْدَ الْمَسْجِدِ.",a["examples_ar"])
