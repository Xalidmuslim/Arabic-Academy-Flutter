import json
import unittest
import unicodedata as u
from pathlib import Path
D = Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print330RightTail(unittest.TestCase):
    def test_concept_and_intelligible_and_plurals(self):
        a=find('entries_nouns_education_20261025.json','ind_noun_education_20261025_046')
        self.assertEqual(a['example_evidence'][:3],['printed_source_example']*3)
        self.assertIn('غَامِضٌ',a['antonyms'][0])
        b,=read('entries_bayna_print330_right_tail_20261217.json')
        self.assertEqual(b['arabic'],'مَقَابِرُ')
        self.assertEqual(b['source_provenance']['cross_reference'],'مَقْبَرَةٌ')
    def test_eloquence_and_benefit_keep_ids(self):
        a=find('entries_bayna_textbook_v4u08_20261211.json','bayna_textbook_v4u08_045')
        b=find('entries_adjectives_cognition_20261025.json','ind_adjective_cognition_20261025_097')
        self.assertTrue(a['book_references'])
        self.assertEqual(a['example_evidence'][0],'printed_source_example')
        self.assertEqual(b['example_evidence'][:3],['printed_source_example']*3)
        self.assertIn(u.normalize('NFC','مُفِيدَةٍ'),b['examples_ar'][0])
