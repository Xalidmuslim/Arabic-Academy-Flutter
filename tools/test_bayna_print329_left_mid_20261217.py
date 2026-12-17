import json
import unittest
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print329LeftMid(unittest.TestCase):
    def test_desert_and_salvation_and_concepts(self):
        a,b=read('entries_bayna_print329_left_mid_20261217.json')
        self.assertEqual(a['arabic'],'مَفَازَةٌ')
        self.assertEqual(a['source_provenance']['quran_reference'],'3:188')
        self.assertEqual(a['example_evidence'][1],'printed_quran_excerpt')
        self.assertEqual(b['source_provenance']['cross_reference'],'مَفْهُومٌ')
    def test_joints_and_jurist_kept_separate(self):
        a=find('entries_bayna_textbook_v3u14_20261207.json','bayna_textbook_v3u14_068')
        b=find('entries_bayna_textbook_v4u08_20261211.json','bayna_textbook_v4u08_044')
        self.assertEqual(a['source_provenance']['cross_reference'],'مِفْصَلٌ')
        self.assertEqual(b['arabic'],'مُفْتٍ')
        self.assertTrue(a['book_references'])
        self.assertTrue(b['book_references'])
        self.assertEqual(b['example_evidence'][:2],['printed_source_example']*2)
