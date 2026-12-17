import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print338LeftTop(unittest.TestCase):
    def test_strong_dislike_and_salt_shaker_new_heads(self):
        a,b=read('entries_bayna_print338_left_top_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مَمْقُوتٌ','مِمْلَحَةٌ'))
        self.assertTrue(a['antonyms'])
        self.assertEqual(b['examples_ar'],['خُذْ مِنَ الْمِمْلَحَةِ قَلِيلًا مِنَ الْمِلْحِ.'])
        self.assertFalse(b['antonyms'])

    def test_boredom_and_possibility_aliases(self):
        for f,key in [('entries_adjectives_cognition_20261025.json','ind_adjective_cognition_20261025_073'),('entries_adjectives_cognition_20261025.json','ind_adjective_cognition_20261025_094'),('entries_level3_05_06.json','l3u05_026')]:
            e=get(f,key)
            self.assertEqual(e['source_provenance']['print_column'],'left')
            self.assertEqual(e['source_provenance']['printed_page'],338)
            self.assertEqual(e['example_evidence'][0],'printed_source_example')
