import json
import unittest
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print330LeftTop(unittest.TestCase):
    def test_equivalent_and_opposite_place(self):
        x=find('entries_bayna_textbook_v2u04_20261210.json','bayna_textbook_v2u04_049')
        self.assertEqual(x['arabic'],'مُقَابِلَ')
        self.assertEqual(x['source_provenance']['printed_headword'],'مُقَابِلٌ')
        self.assertTrue(x['source_provenance']['existing_adverbial_headword_retained'])
        self.assertTrue(x['book_references'])
        self.assertIn('مُقَابِلُ الْمَدْرَسَةِ',x['examples_ar'][1])
    def test_meeting_comparison_and_person(self):
        a=find('entries.json','l2u06_025')
        self.assertEqual(a['example_evidence'][:2],['printed_source_example']*2)
        for p,k in [('entries_daily_education_20261025.json','editorial_daily_education_20261025_054'),('entries_level4_draft_01_02.json','l4draft01_029')]:
            x=find(p,k)
            self.assertEqual(x['example_evidence'][:2],['printed_source_example']*2)
        b,=read('entries_bayna_print330_left_top_20261217.json')
        self.assertEqual(b['arabic'],'مُقَاتِلٌ')
        self.assertIn('الْمُقَاتِلِينَ',b['examples_ar'][0])
