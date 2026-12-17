import json
import unittest
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print331LeftTop(unittest.TestCase):
    def test_existing_ids_survive(self):
        a=find('entries_bayna_textbook_v3u11_20261210.json','bayna_textbook_v3u11_046')
        b=find('entries_editorial_culinary_20261026.json','editorial_culinary_20261026_007')
        self.assertTrue(a['book_references'])
        self.assertEqual(a['synonyms'],['قَتِيلٌ'])
        self.assertEqual(b['arabic'],'مِقْدَارٌ')
        self.assertEqual(b['example_evidence'][0],'printed_source_example')
    def test_brave_and_capacity_separate(self):
        a,b=read('entries_bayna_print331_left_top_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مِقْدَامٌ','مَقْدِرَةٌ'))
        self.assertEqual(a['antonyms'],['جَبَانٌ'])
        self.assertEqual(b['example_evidence'],['printed_source_example']*2)
