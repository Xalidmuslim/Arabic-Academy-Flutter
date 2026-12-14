import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint173RightLowerTest(unittest.TestCase):
    def test_denotation_causative_and_saturday(self):
        def get(f, i):
            return next(e for e in json.loads((D / f).read_text())['entries'] if e['id'] == i)
        cause = get('entries_semantic_disambiguation_20261025.json', 'semantic_polysemy_20261025_030')
        verb = get('entries_bayna_textbook_v3u07_20261210.json', 'bayna_textbook_v3u07_021')
        week = get('entries.json', 'l1u3_046')
        self.assertIn(verb['book_reference'], verb['book_references'])
        self.assertEqual(cause['source_provenance']['printed_plural'], 'أَسْبَابٌ')
        self.assertTrue(verb['examples_ar'][0].startswith(normalize('NFC', 'تَسَبَّبَتِ الْأَمْطَارُ')))
        self.assertEqual(week['source_provenance']['quran_reference'], '2:65')
        self.assertTrue(week['examples_ar'][0].endswith(normalize('NFC', 'فِي السَّبْتِ')))
        self.assertNotIn('فَقُلْنَا', week['examples_ar'][0])
