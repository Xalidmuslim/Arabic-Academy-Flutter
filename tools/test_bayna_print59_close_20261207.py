"""Keep the examples on the next page attached to the printed headword."""
import unittest
from tools.test_bayna_print56_open_20261207 import read
class Print59Close(unittest.TestCase):
    def test_headword_and_continuation(self):
        rows=read("entries_bayna_print59_20261207.json")["entries"][10:]
        self.assertEqual([r["arabic"] for r in rows],["اِنْزِعَاجٌ","اِنْزَعَجَ","اِنْسَجَمَ","اِنْشِرَاحٌ","اِنْشَرَحَ"])
        r=rows[-1]
        self.assertEqual((r["source_provenance"]["printed_page"],r["source_provenance"]["printed_continuation_page"]),(59,60))
        self.assertEqual(r["visual_verification"]["related_root_example_indices"],[1])
        self.assertEqual(r["examples_ar"][1],"﴿أَلَمْ نَشْرَحْ لَكَ صَدْرَكَ﴾")
        for i in ("l3u03_011","l3u03_031"):
            e=next(x for x in read("entries_level3_03_04.json")["entries"] if x["id"]==i)
            self.assertEqual(e["source_provenance"]["printed_page"],59)
