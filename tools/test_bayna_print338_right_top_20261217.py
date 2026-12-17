import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print338RightTop(unittest.TestCase):
    def test_full_and_eraser_new_heads(self):
        a,b=read('entries_bayna_print338_right_top_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مُمْتَلِئٌ','مِمْحَاةٌ'))
        self.assertEqual(a['examples_ar'],[norm('الْمَسْجِدُ مُمْتَلِئٌ بِالْمُصَلِّينَ.')])
        self.assertIn('مَمَاحٍ',b['grammar'][0])
        self.assertEqual(b['example_evidence'],['printed_source_example']*2)

    def test_actor_three_passages_and_existing_enjoyable_id(self):
        e=get('entries_nouns_arts_media_20261026.json','editorial_arts_20261026_087')
        self.assertEqual(e['source_provenance']['print_column'],'right')
        self.assertTrue(len(e['additional_meanings_ar'])>=2)
        self.assertEqual(e['example_evidence'][:3],['printed_source_example']*3)
        f=get('entries_bayna_textbook_v4u12_20261212.json','bayna_textbook_v4u12_054')
        self.assertTrue(f['book_references'])
        self.assertEqual(f['example_evidence'][:2],['printed_source_example']*2)
