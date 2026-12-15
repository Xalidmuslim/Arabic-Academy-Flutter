import json
import unicodedata
import unittest
from pathlib import Path


class Print188RightBottomTest(unittest.TestCase):
    def test_paired_plural_and_source_boundaries(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print188_right_bottom_20261215.json'
        self.assertIn(f'assets/data/{f}', json.loads((data / 'corpus_manifest.json').read_text())['files'])
        plural, doubt, far = json.loads((data / f).read_text())['entries']
        self.assertEqual(plural['source_provenance']['printed_headword'], n('شُبَهٌ وَشُبُهَاتٌ'))
        self.assertEqual(plural['source_provenance']['cross_reference'], doubt['arabic'])
        self.assertNotEqual(doubt['example_evidence'][0], doubt['example_evidence'][1])
        self.assertEqual(far['arabic'], n('شَتَّانَ'))
        self.assertEqual(far['examples_ar'][1], n('شَتَّانَ مَا بَيْنَكَ وَبَيْنَ أَخِيكَ.'))
        rows = json.loads((data / 'entries.json').read_text())['entries']
        winter = next(e for e in rows if e['id'] == 'l1u10_010')
        self.assertEqual(winter['examples_ar'][1], n('رِحْلَةَ الشِّتَاءِ وَالصَّيْفِ'))
        self.assertEqual(winter['source_provenance']['quran_reference'], '106:2')
        self.assertEqual(winter['example_evidence'][1], 'printed_quran_excerpt')
