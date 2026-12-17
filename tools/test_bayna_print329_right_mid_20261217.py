import json
import unittest
import unicodedata as u
from pathlib import Path
D = Path('assets/data')
F = 'entries_bayna_print329_right_mid_20261217.json'
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print329RightMid(unittest.TestCase):
    def test_angered_and_bathtub(self):
        a,b=read(F)
        self.assertEqual((a['arabic'],b['arabic']),('مُغْضَبٌ','مَغْطَسٌ'))
        self.assertEqual(len(a['examples_ar']),2)
        self.assertEqual(b['example_evidence'],['printed_source_example'])
        self.assertEqual(b['source_provenance']['printed_page'],329)
    def test_covered_and_forgiveness_keep_evidence_and_links(self):
        c=find('entries_bayna_textbook_v3u15_20261208.json','bayna_textbook_v3u15_041')
        d=find('entries_level2_11_12.json','l2u11_021')
        self.assertEqual(c['example_evidence'][:2],['printed_source_example']*2)
        self.assertIn(u.normalize('NFC','مَكْشُوفٌ'),c['antonyms'][0])
        self.assertTrue(c['book_references'])
        self.assertTrue(d['book_references'])
        self.assertEqual(d['source_provenance']['quran_reference'],'2:268')
        self.assertEqual(d['example_evidence'][1],'printed_quran_excerpt')
