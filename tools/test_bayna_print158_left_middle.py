import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
NEW='entries_bayna_print158_left_middle_20261214.json'

def n(s):
    return normalize('NFC',s)

class BaynaPrint158LeftMiddleTest(unittest.TestCase):
    def setUp(self):
        self.a,self.b,self.c=json.loads((ROOT/NEW).read_text())['entries']

    def test_exact_printed_quran_boundaries_and_companion_plural_forms(self):
        self.assertEqual(self.a['examples_ar'][1],n('رَفِيعُ الدَّرَجَاتِ ذُو الْعَرْشِ'))
        self.assertEqual(self.a['source_provenance']['quran_reference'],'40:15')
        self.assertEqual(self.b['examples_ar'][2],n('وَحَسُنَ أُولَٰئِكَ رَفِيقًا'))
        self.assertEqual(self.b['source_provenance']['quran_reference'],'4:69')
        self.assertEqual(self.b['source_provenance']['printed_plurals'],['رِفَاقٌ','رُفَقَاءُ'])
        self.assertIn('تَمْيِيزًا',self.b['usage_note_ar'])
        self.assertIn('حَالًا',self.b['usage_note_ar'])

    def test_double_consonant_verb_keeps_both_printed_senses(self):
        self.assertEqual(self.c['arabic'],n('رَقَّ'))
        self.assertEqual(self.c['source_provenance']['printed_present'],n('يَرِقُّ'))
        self.assertEqual(self.c['source_provenance']['printed_masdars'],list(map(n,['رَقًّا','رِقَّةً'])))
        self.assertIn('جَوْعَانَ',self.c['examples_ar'][0])
        self.assertIn(f'assets/data/{NEW}',(ROOT/'corpus_manifest.json').read_text())
