import json
import unicodedata
import unittest
from pathlib import Path


class Print191RightTopTest(unittest.TestCase):
    def test_crossrefs_and_stable_sunrise_artery(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print191_right_top_20261215.json'
        self.assertIn(f'assets/data/{f}', json.loads((data / 'corpus_manifest.json').read_text())['files'])
        evils, terms = json.loads((data / f).read_text())['entries']
        self.assertEqual(evils['source_provenance']['cross_reference'], n('شَرٌّ'))
        self.assertEqual(terms['source_provenance']['cross_reference'], n('شَرْطٌ'))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)

        sun = row('entries_level3_01_02.json', 'l3u02_015')
        self.assertEqual(sun['source_provenance']['pdf_page'], 195)
        self.assertIn(n('غُرُوبُ الشَّمْسِ'), sun['antonyms'])
        artery = row('entries_nouns_health_20261025.json', 'ind_noun_health_20261025_058')
        self.assertEqual(artery['examples_ar'][1], n('الْمَاءُ شِرْيَانُ الْحَيَاةِ.'))
        self.assertTrue(any(r.get('printed_glossary_position') == 33 for r in artery['book_references']))
