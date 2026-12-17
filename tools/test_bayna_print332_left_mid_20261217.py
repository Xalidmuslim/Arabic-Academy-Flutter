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
class Print332LeftMid(unittest.TestCase):
    def test_three_resident_senses_and_quran_boundaries(self):
        x=find('entries_nouns_community_20261025.json','ind_noun_community_20261026_003')
        self.assertEqual(x['source_provenance']['quran_references'],['9:21','14:40'])
        self.assertTrue(x['examples_ar'][0].endswith('نَعِيمٌ مُقِيمٌ'))
        self.assertTrue(x['examples_ar'][2].endswith(u.normalize('NFC','مُقِيمَ الصَّلَاةِ')))
        self.assertTrue(x['additional_meanings_ar'])
    def test_reward_keeps_textbook_links_and_resister_is_separate(self):
        x=find('entries_bayna_textbook_v2u08_20261210.json','bayna_textbook_v2u08_044')
        self.assertTrue(x['book_references'])
        self.assertEqual(x['example_evidence'][0],'printed_source_example')
        a,=read('entries_bayna_print332_left_mid_20261217.json')
        self.assertEqual(a['arabic'],'مُكَافِحٌ')
