"""No duplicates for previously saved discipline/lights entries."""
import unittest
from tools.test_bayna_print56_open_20261207 import read
class Print60Open(unittest.TestCase):
    def test_original_and_cross_references(self):
        f="entries_bayna_print60_20261207.json"
        self.assertIn("assets/data/"+f,read("corpus_manifest.json")["files"])
        a=read(f)["entries"][:3]
        self.assertEqual([e["arabic"] for e in a],["اِنْصِرَافٌ","اِنْصَرَفَ","اِنْطِبَاعٌ"])
        self.assertEqual(a[0]["source_provenance"]["cross_reference"],"اِنْصَرَفَ")
        self.assertEqual(a[1]["example_evidence"].count("printed_source_example"),3)
        for f,i,p in (("entries_level3_01_02.json","l3u02_031",2),("entries_verbs_nature_20261025.json","editorial_verbs_nature_20261025_038",1)):
            e=next(r for r in read(f)["entries"] if r["id"]==i)
            self.assertEqual(e["source_provenance"]["printed_page"],60)
            self.assertEqual(e["example_evidence"].count("printed_source_example"),p)
