import json
from pathlib import Path
import unittest

class Print45(unittest.TestCase):
    p=Path('assets/data')
    def rows(self,fn):
        return json.loads((self.p/fn).read_text())['entries']
    def row(self,fn,key):
        return next(e for e in self.rows(fn) if e['id']==key)

    def test_right_opening_and_existing_ids(self):
        f='entries_bayna_print45_20261207.json'
        self.assertIn(str(self.p/f),json.loads((self.p/'corpus_manifest.json').read_text())['files'])
        rows=self.rows(f)[:3]
        self.assertEqual([e['arabic'] for e in rows],['اِسْتِخْرَاجٌ','اِسْتَخْلَفَ','اِسْتَدَانَ'])
        self.assertEqual(rows[1]['example_evidence'][0],'printed_example_with_editorial_vocalization')
        self.assertEqual(rows[1]['examples_ar'][1],'﴿لَيَسْتَخْلِفَنَّهُمْ فِي الْأَرْضِ كَمَا اسْتَخْلَفَ الَّذِينَ مِنْ قَبْلِهِمْ﴾')
        for fn,key,n in [('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_088',2),('entries_level2_13_14.json','l2u13_028',2),('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_017',2)]:
            e=self.row(fn,key)
            self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(45,49))
            self.assertEqual(e['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(e['example_evidence'][-1],'editorial_example_i3rab_reviewed')
