import json
import unittest
import unicodedata as u
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print329LeftTail(unittest.TestCase):
    def test_key_ids_and_vowels(self):
        for p,k in [('entries.json','demo_new1'),('entries_level2_15_16.json','l2u16_032'),('entries_practical_home_20261025.json','editorial_home_20261025_008'),('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_043')]:
            x=find(p,k)
            self.assertEqual(x['arabic'],'مِفْتَاحٌ')
            self.assertEqual(x['examples_ar'][0],'أَيْنَ مِفْتَاحُ الْبَابِ؟')
            self.assertEqual(x['source_provenance']['print_column'],'left')
        x=find('entries_level2_15_16.json','l2u16_032')
        self.assertIn('مِفْتَاحَ الْإِضَاءَةِ',x['examples_ar'][1])
    def test_entrancement_and_tablecloth(self):
        x=find('entries_bayna_textbook_v4u09_20261211.json','bayna_textbook_v4u09_056')
        self.assertEqual(x['example_evidence'][0],'printed_source_example')
        self.assertTrue(x['book_references'])
        a,=read('entries_bayna_print329_left_tail_20261217.json')
        self.assertEqual(a['arabic'],'مِفْرَشٌ')
        self.assertEqual(a['examples_ar'][0],'عَلَى الْمَائِدَةِ مِفْرَشٌ جَمِيلٌ.')
