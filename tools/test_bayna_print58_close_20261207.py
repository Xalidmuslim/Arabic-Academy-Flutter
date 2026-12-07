"""Confirm all final headings and preserve attached legacy examples."""
import unittest
from unicodedata import normalize
from tools.test_bayna_print56_open_20261207 import read

class Print58CloseTest(unittest.TestCase):
    def test_tail_and_existing_ids(self):
        a=read("entries_bayna_print58_20261207.json")["entries"][10:]
        self.assertEqual([r["arabic"] for r in a],["اِنْتِقَالٌ","اِنْتِقَامٌ","اِنْتَقَدَ","اِنْتَقَضَ","اِنْتَقَمَ","اِنْتِهَاءٌ"])
        self.assertEqual([r["example_evidence"].count("printed_source_example") for r in a],[0,0,2,1,4,0])
        self.assertEqual(a[-1]["source_provenance"]["cross_reference"],"اِنْتَهَى")
        for name,i,ex in (
            ("entries.json","l1u11_017","اِنْتَقَلْنَا إِلَى جُدَّةَ."),
            ("entries_level2_13_14.json","l2u13_025","يَنْتَمِي الطَّالِبُ إِلَى بَلَدِهِ."),
        ):
            r=next(e for e in read(name)["entries"] if e["id"]==i)
            self.assertEqual(r["source_provenance"]["printed_page"],58)
            self.assertEqual(r["example_evidence"].count("printed_source_example"),2)
            self.assertIn(normalize("NFC",ex),r["examples_ar"])
