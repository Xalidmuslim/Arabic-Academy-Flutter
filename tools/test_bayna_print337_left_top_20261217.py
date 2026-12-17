import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print337LeftTop(unittest.TestCase):
    def test_plural_king_and_full_cup(self):
        e,=read('entries_bayna_print337_left_top_20261217.json')
        self.assertEqual(e['arabic'],'مُلُوكٌ')
        self.assertEqual(e['source_provenance']['cross_reference'],'مَلِكٌ')
        c=get('entries_bayna_textbook_v3u15_20261208.json','bayna_textbook_v3u15_045')
        self.assertEqual(c['source_provenance']['printed_page'],337)
        self.assertEqual(c['examples_ar'][:2],list(map(norm,['الْكُوبُ مَلِيءٌ بِالْعَصِيرِ.','الْغُرْفَةُ مَلِيئَةٌ بِالطُّلَّابِ.'])))
    def test_million_and_billion_and_stable_links(self):
        a=get('entries_bayna_textbook_v2u04_20261210.json','bayna_textbook_v2u04_050')
        b=get('entries_bayna_textbook_v2u07_20261210.json','bayna_textbook_v2u07_049')
        c=get('entries_adjectives_material_20261025.json','ind_adjective_material_20261025_040')
        for e in (a,b,c):
            self.assertTrue(e['book_references'])
            self.assertEqual(e['source_provenance']['pdf_page'],340)
            self.assertEqual(e['example_evidence'][0],'printed_source_example')
        self.assertIn('١٬٠٠٠٬٠٠٠٬٠٠٠',a['additional_meanings_ar'][0])
        self.assertIn('١٬٠٠٠٬٠٠٠',b['additional_meanings_ar'][0])
