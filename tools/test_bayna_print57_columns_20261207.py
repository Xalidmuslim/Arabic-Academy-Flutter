"""Printed page 57 column transition and existing election article."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Print57ColumnsTest(unittest.TestCase):
    def test_reviewed_transition_and_old_election_id(self):
        rows = read("entries_bayna_print57_20261207.json")["entries"][5:9]
        self.assertEqual([r["arabic"] for r in rows], ["اِنْتِحَارٌ","اِنْتَحَبَ","اِنْتَحَرَ","اِنْتَخَبَ"])
        self.assertEqual([r["example_evidence"].count("printed_source_example") for r in rows],[0,1,1,2])
        e = next(r for r in read("entries_nouns_community_20261025.json")["entries"] if r["id"]=="ind_noun_community_20261026_110")
        self.assertEqual(e["source_provenance"]["cross_reference"],"اِنْتَخَبَ")
        self.assertIn("أُعْلِنَتْ مَوَاعِيدُ الِانْتِخَابَاتِ.",e["examples_ar"])
        self.assertEqual(e["source_provenance"]["printed_page"],57)
