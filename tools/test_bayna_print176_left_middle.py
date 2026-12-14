import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint176LeftMiddleTests(unittest.TestCase):
    def test_exact_print_and_quran_spans(self):
        path = 'assets/data/entries_bayna_print176_left_middle_20261214.json'
        self.assertIn(path, Path('assets/data/corpus_manifest.json').read_text())
        fortune, inner, mirage = json.loads(Path(path).read_text())['entries']
        self.assertEqual(fortune['examples_ar'], [normalize('NFC', 'الَّذِينَ يُنْفِقُونَ فِي السَّرَّاءِ وَالضَّرَّاءِ')])
        self.assertEqual(inner['source_provenance']['cross_reference'], 'سَرِيرَةٌ')
        self.assertEqual(mirage['examples_ar'][1], normalize('NFC', 'أَعْمَالُهُمْ كَسَرَابٍ بِقِيعَةٍ يَحْسَبُهُ الظَّمْآنُ مَاءً'))
        self.assertEqual(mirage['source_provenance']['quran_reference'], '24:39')
        self.assertEqual([e['id'][-3:] for e in [fortune, inner, mirage]], ['013','014','015'])
        self.assertTrue(all(not e['book_references'] for e in [fortune, inner, mirage]))
