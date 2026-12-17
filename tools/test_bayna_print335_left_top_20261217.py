import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print335LeftTop(unittest.TestCase):
    def test_sailor_old_ids_preserved(self):
        for f, key in [('entries_daily_travel_20261025.json','editorial_daily_travel_20261025_033'),('entries_nouns_transport_20261025.json','ind_noun_transport_20261026_126')]:
            e = get(f,key)
            self.assertEqual(e['source_provenance']['print_column'],'left')
            self.assertEqual(e['source_provenance']['pdf_page'],338)
            self.assertEqual(e['example_evidence'],['printed_source_example']*2+['editorial_example_i3rab_reviewed'])

    def test_observer_and_observation_under_distinct_vowels(self):
        e,x = read('entries_bayna_print335_left_top_20261217.json')
        self.assertEqual((e['arabic'],x['arabic']),('مُلَاحِظٌ','مَلَاذٌ'))
        for f,key in [('entries_nouns_health_20261025.json','ind_noun_health_20261025_117'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_035'),('entries_level4_draft_01_02.json','l4draft01_036')]:
            note = get(f,key)
            self.assertEqual(note['arabic'],'مُلَاحَظَةٌ')
            self.assertEqual(note['example_evidence'][:2],['printed_source_example']*2)
            self.assertIn(norm('شَفَهِيًّا'),note['usage_note_ar'])
