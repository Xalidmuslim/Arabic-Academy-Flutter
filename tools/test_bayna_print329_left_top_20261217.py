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
class Print329LeftTop(unittest.TestCase):
    def test_plurals_keep_printed_references(self):
        a,=read('entries_bayna_print329_left_top_20261217.json')
        self.assertEqual(a['arabic'],'مَفَارِشُ')
        self.assertEqual(a['source_provenance']['cross_reference'],'مِفْرَشٌ')
        b=find('entries_bayna_textbook_v3u05_20261210.json','bayna_textbook_v3u05_034')
        c=find('entries_bayna_textbook_v4u07_20261211.json','bayna_textbook_v4u07_028')
        self.assertEqual(b['source_provenance']['cross_reference'],'مِفْتَاحٌ')
        self.assertEqual(c['source_provenance']['cross_reference'],'مَفْخَرَةٌ')
        self.assertEqual(c['example_evidence'][0],'printed_source_example')
    def test_both_surprise_ids_keep_book_links_not_only_positive_sense(self):
        for p,k in [('entries_level3_07_08.json','l3u08_017'),('entries_level3_15_16.json','l3u16_017')]:
            x=find(p,k)
            self.assertTrue(x['book_references'])
            self.assertEqual(x['example_evidence'][:2],['printed_source_example']*2)
            self.assertIn('الْمُحْزِنُ',x['examples_ar'][1])
