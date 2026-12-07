"""Right column: fixed editorial season, stable previously saved IDs."""
import unittest
from tools.test_bayna_print56_open_20261207 import read
class Print59Right(unittest.TestCase):
    def test_examples_have_distinct_provenance(self):
        for p,i in (("entries.json","l1u7_024"),("entries_verbs_social_20261025.json","editorial_verbs_social_20261025_104")):
            r=next(e for e in read(p)["entries"] if e["id"]==i)
            self.assertEqual(r["source_provenance"]["printed_page"],59)
            self.assertIn("الْخَرِيفُ",r["examples_ar"][1])
            self.assertIn("الصَّيْفُ",r["examples_ar"][3])
            self.assertEqual(r["example_evidence"].count("printed_source_example"),3)
        a=read("entries_bayna_print59_20261207.json")["entries"][4:7]
        self.assertEqual([x["arabic"] for x in a],["اِنْحِدَارٌ","اِنْحَدَرَ","اِنْحِرَافٌ"])
        self.assertEqual(a[1]["example_evidence"].count("printed_source_example"),3)
