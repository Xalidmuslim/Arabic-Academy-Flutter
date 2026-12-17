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
class Print331LeftTail(unittest.TestCase):
    def test_sacred_quote_complete(self):
        a,=read('entries_bayna_print331_left_tail_20261217.json')
        self.assertEqual(a['arabic'],u.normalize('NFC','مُقَدَّسٌ'))
        self.assertEqual(a['source_provenance']['quran_reference'],'5:21')
        self.assertEqual(a['example_evidence'][1],'printed_quran_full_verse')
    def test_course_and_scheduled_are_not_conflated(self):
        for p,k in [('entries_nouns_education_20261025.json','ind_noun_education_20261025_007'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_002')]:
            a=find(p,k)
            self.assertEqual(a['example_evidence'][:3],['printed_source_example']*3)
            self.assertTrue(a['additional_meanings_ar'])
    def test_intro_headquarters_and_reading(self):
        for p,k in [('entries_nouns_education_20261025.json','ind_noun_education_20261025_033'),('entries_bayna_textbook_v4u04_20261211.json','bayna_textbook_v4u04_046'),('entries_adjectives_cognition_20261025.json','ind_adjective_cognition_20261025_038')]:
            a=find(p,k)
            self.assertEqual(a['example_evidence'][:2],['printed_source_example']*2)
