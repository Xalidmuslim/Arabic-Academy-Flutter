"""Close right column and protect original travel example."""
import unittest
from tools.test_bayna_print56_open_20261207 import read
class Print60Right(unittest.TestCase):
    def test_end_of_column_and_stable_old_word(self):
        a=read("entries_bayna_print60_20261207.json")["entries"][3:5]
        self.assertEqual([r["arabic"] for r in a],["اِنْعِدَامٌ","اِنْعَدَمَ"])
        self.assertEqual(a[0]["source_provenance"]["cross_reference"],"اِنْعَدَمَ")
        self.assertEqual(a[1]["example_evidence"].count("printed_source_example"),2)
        r=next(e for e in read("entries.json")["entries"] if e["id"]=="l2u04_044")
        self.assertEqual(r["source_provenance"]["printed_page"],60)
        self.assertEqual(r["example_evidence"].count("printed_source_example"),2)
        self.assertIn("انْطَلَقَتِ الْحَافِلَةُ فِي الصَّبَاحِ.",r["examples_ar"])
