import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTwentySixPartThree(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (557, 'أَقْفَرَ', 'grammar', 'مُقْفِرٌ'),
            (558, 'أَقْفَلَ', 'antonyms', 'فَتَحَ'),
            (559, 'إِقْلَاعٌ', 'antonyms', 'هُبُوطٌ'),
            (560, 'أَقْلَامٌ', 'grammar', 'قِلَامٌ'),
            (561, 'أَقْلَعَ', 'antonyms', 'وَاصَلَ'),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), raw[field] if isinstance(raw[field], str) else ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t26/30\tyes\tchecked_2026-12-06\n')

                spans = overlay[word]['examples']
                self.assertEqual([i for i, row in enumerate(spans)
                                  if row.get('provenance') == 'printed_source_example'],
                                 {557: [0, 1], 558: [0], 561: [0, 1]}.get(key, []))
        for file, key in (
            ('entries_daily_travel_20261025', 'editorial_daily_travel_20261025_014'),
            ('entries_nouns_transport_20261025', 'ind_noun_transport_20261026_104'),
        ):
            row = index(file, 'id')[key]
            self.assertEqual(row['arabic'], 'إِقْلَاعٌ')
            self.assertNotIn('source_provenance', row)
            self.assertTrue(row['antonyms'])
