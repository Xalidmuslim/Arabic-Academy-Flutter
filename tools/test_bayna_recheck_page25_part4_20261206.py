import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTwentyFivePartFour(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (537, 'أَقَامَ', 'grammar', 'مُقِيمٌ'),
            (538, 'إِقَامَةٌ', 'antonyms', 'رَحِيلٌ'),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), raw[field] if isinstance(raw[field], str) else ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t25/29\tyes\tchecked_2026-12-06\n')

                spans = overlay[word]['examples']
                self.assertEqual([i for i, row in enumerate(spans)
                                  if row.get('provenance') == 'printed_source_example'],
                                 list(range(5)) if key == 537 else [])
        for file, key, word in (
            ('entries', 'l1u13_015', 'أَقَامَ'),
            ('entries', 'l1u13_021', 'إِقَامَةٌ'),
            ('entries_level3_03_04', 'l3u03_010', 'إِقَامَةٌ'),
            ('entries_daily_travel_20261025', 'editorial_daily_travel_20261025_048', 'إِقَامَةٌ'),
            ('entries_nouns_community_20261025', 'ind_noun_community_20261026_005', 'إِقَامَةٌ'),
        ):
            with self.subTest(key=key):
                row = index(file, 'id')[key]
                self.assertEqual(row['arabic'], word)
                self.assertNotEqual(row.get('source_provenance'), original['bayna_scan_v1_538'].get('source_provenance'))
                self.assertTrue(row['synonyms'])
                self.assertTrue(row['antonyms'])
