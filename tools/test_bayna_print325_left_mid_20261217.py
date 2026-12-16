import json
import unicodedata
import unittest
from pathlib import Path
from validate_dictionary import load_corpus

D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print325_left_mid_20261217.json'

def read(name): return json.loads((D/name).read_text())
def n(s): return unicodedata.normalize("NFC",s)
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)

class PrintedPage325LeftRest(unittest.TestCase):
    def test_plural_crossrefs_and_missing_singular(self):
        manifest=read('corpus_manifest.json')
        self.assertIn('assets/data/'+F, manifest['files'])
        rows=read(F)['entries']
        self.assertEqual([(x['arabic'],x['source_provenance']['cross_reference']) for x in (rows[0],rows[1],rows[3])],
                         [('مَعَامِلُ','مَعْمَلٌ'),('مَعَانٍ','مَعْنًى'),('مَعَايِيرُ','مِعْيَارٌ')])
        self.assertEqual(rows[4]['arabic'],'مَعْبَدٌ')
        self.assertEqual(rows[4]['examples_ar'][0],'هَلْ فِي بِلَادِكَ مَعَابِدُ؟')
        words={n(x['arabic']):x['id'] for x in load_corpus()['entries']}
        self.assertIn(n('مُعَامِلٌ'),words)
        self.assertNotEqual(words[n('مُعَامِلٌ')],words['مَعَامِلُ'])

    def test_both_verse_references_and_habit_senses(self):
        x=read(F)['entries'][-1]
        self.assertEqual(x['arabic'],'مُعْتَدٍ')
        self.assertEqual(x['source_provenance']['quran_reference'],'2:190; 5:87')
        self.assertEqual(x['examples_ar'][2],n('وَلَا تَعْتَدُوا إِنَّ اللَّهَ لَا يُحِبُّ الْمُعْتَدِينَ'))
        self.assertEqual(x['example_evidence'][2],'printed_quran_excerpt')
        x=by_id('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_149')
        self.assertEqual(x['examples_ar'][1],n('هَلْ أَنْتَ مُعْتَادٌ عَلَى السَّفَرِ لَيْلًا؟'))
        self.assertTrue(any(n('شَخْصٍ') in m for m in x['additional_meanings_ar']))
