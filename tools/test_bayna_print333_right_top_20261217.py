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
class Print333RightTop(unittest.TestCase):
    def test_existing_status_and_broom_plural(self):
        a=find('entries_level3_09_10.json','l3u09_012')
        self.assertEqual(a['example_evidence'][0],'printed_source_example')
        m,=read('entries_bayna_print333_right_top_20261217.json')
        self.assertEqual(m['arabic'],'مَكَانِسُ')
        self.assertEqual(m['source_provenance']['cross_reference'],'مِكْنَسَةٌ')
    def test_makkah_exact_fragment(self):
        x=find('entries.json','l1u6_031')
        self.assertEqual(x['source_provenance']['quran_reference'],'3:96')
        self.assertTrue(x['examples_ar'][0].endswith(u.normalize('NFC','لَلَّذِي بِبَكَّةَ')))
    def test_desk_and_office(self):
        x=find('entries.json','l2u04_016')
        self.assertEqual(x['arabic'],'مَكْتَبٌ')
        self.assertEqual(x['example_evidence'][:4],['printed_source_example']*4)
        self.assertTrue(x['book_references'])
