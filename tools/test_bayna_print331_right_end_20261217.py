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
class Print331RightEnd(unittest.TestCase):
    def test_handles_keep_two_attested_vocalizations_and_ids(self):
        a=find('entries_practical_home_20261025.json','editorial_home_20261025_010')
        b=find('entries_editorial_architecture_20261026.json','editorial_architecture_20261026_036')
        self.assertEqual((a['arabic'],b['arabic']),('مِقْبَضٌ','مَقْبَضٌ'))
        self.assertEqual(a['source_provenance']['printed_headword'],b['source_provenance']['printed_headword'])
        self.assertEqual(a['example_evidence'][:2],['printed_source_example']*2)
    def test_direction_condemnation_and_approval(self):
        a,b=read('entries_bayna_print331_right_mid_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مُقْبِلٌ','مَقْبُوحٌ'))
        self.assertEqual(b['source_provenance']['quran_reference'],'28:42')
        self.assertIn('مُدْبِرٌ',a['antonyms'][0])
        x=find('entries_adjectives_cognition_20261025.json','ind_adjective_cognition_20261025_077')
        self.assertEqual(x['antonyms'],['مَرْفُوضٌ'])
    def test_verb_and_exact_quran_quote(self):
        x,=read('entries_bayna_print331_right_tail_20261217.json')
        self.assertEqual(x['arabic'],'مَقَتَ')
        self.assertEqual(x['source_provenance']['quran_reference'],'61:3')
        self.assertEqual(x['example_evidence'][2],'printed_quran_full_verse')
        self.assertTrue(x['examples_ar'][2].endswith('مَا لَا تَفْعَلُونَ'))
