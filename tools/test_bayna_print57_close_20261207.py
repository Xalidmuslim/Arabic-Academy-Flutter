"""Complete both columns while preserving both old spread cards."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Print57CloseTest(unittest.TestCase):
    def test_page_closes_with_stable_headwords_and_witness(self):
        a=read("entries_bayna_print57_20261207.json")["entries"]
        self.assertEqual([e["arabic"] for e in a[9:14]],["اِنْتَدَبَ","اِنْتَزَعَ","اِنْتَسَبَ","اِنْتِشَارٌ","اِنْتَشَلَ"])
        self.assertEqual(a[12]["source_provenance"]["cross_reference"],"اِنْتَشَرَ")
        for name,i in (("entries_level2_09_10.json","l2u09_029"),("entries_verbs_nature_20261025.json","editorial_verbs_nature_20261025_026")):
            r=next(e for e in read(name)["entries"] if e["id"]==i)
            self.assertIn("﴿فَإِذَا طَعِمْتُمْ فَانْتَشِرُوا﴾",r["examples_ar"])
            self.assertEqual(r["example_evidence"].count("printed_source_example"),5)
            self.assertEqual(r["source_provenance"]["printed_page"],57)
