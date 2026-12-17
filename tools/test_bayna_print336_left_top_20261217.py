import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print336LeftTop(unittest.TestCase):
    def test_file_scan_differs_from_standard_and_keeps_three_ids(self):
        for f,key in [('entries_daily_education_20261025.json','editorial_daily_education_20261025_019'),('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_054'),('entries_nouns_technology_20261025.json','ind_noun_technology_20261026_045')]:
            e = get(f,key)
            self.assertEqual(norm(e['arabic']),norm('مِلَفٌّ'))
            self.assertEqual(e['source_provenance']['printed_headword'],norm('مَلَفٌّ'))
            self.assertEqual(e['visual_verification']['status'],'printed_vocalization_conflict_requires_review')
            self.assertIn(norm('مِلَفَّاتٍ'),e['examples_ar'][0])
            self.assertIn(norm('مَلَفَّاتٍ'),e['source_provenance']['printed_example_ar'])

    def test_spoken_or_rejected_and_tweezers_open_variant(self):
        spoken,tweezers = read('entries_bayna_print336_left_top_20261217.json')
        self.assertEqual((spoken['arabic'],tweezers['arabic']),('مَلْفُوظٌ','مِلْقَاطٌ'))
        self.assertEqual(spoken['example_evidence'],['printed_source_example']*2)
        self.assertEqual(tweezers['source_provenance']['printed_alternate_headword'],'مَلْقَطٌ')
        self.assertIn('requires_review',tweezers['visual_verification']['status'])

    def test_stadium_aliases(self):
        for f,key in [('entries_nouns_community_20261025.json','ind_noun_community_20261026_079'),('entries.json','l2u02_010')]:
            e=get(f,key)
            self.assertEqual(e['source_provenance']['pdf_page'],339)
            self.assertEqual(e['examples_ar'][0],'نَلْعَبُ كُرَةَ الْقَدَمِ فِي الْمَلْعَبِ الْكَبِيرِ.')
