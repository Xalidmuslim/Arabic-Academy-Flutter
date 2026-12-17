import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print338LeftMid(unittest.TestCase):
    def test_kingdom_new_and_filled_preserved(self):
        e,=read('entries_bayna_print338_left_mid_20261217.json')
        self.assertEqual(e['arabic'],'مَمْلَكَةٌ')
        self.assertEqual(e['source_provenance']['print_column'],'left')
        f=get('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_038')
        self.assertEqual(f['examples_ar'][0],'الْكُوبُ مَمْلُوءٌ بِالْعَصِيرِ.')
        self.assertIn('فَارِغٌ',f['antonyms'])
    def test_ownership_sense_retained_alongside_historical_citation(self):
        e=get('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_117')
        self.assertEqual(e['source_provenance']['printed_page'],338)
        self.assertTrue(any(x.startswith('عَبْدٌ') for x in e['additional_meanings_ar']))
        self.assertTrue(e['meaning_ar'].startswith('يَخْتَصُّ') or norm(e['meaning_ar']).startswith(norm('يَخْتَصُّ')))
        self.assertEqual(e['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
