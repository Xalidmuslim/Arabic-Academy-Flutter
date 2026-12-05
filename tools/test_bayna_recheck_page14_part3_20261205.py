import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageFourteenPartThree(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        expected = (
            (297, 'أُسْوَةٌ', 'synonyms', 'قُدْوَةٌ'),
            (298, 'أَسْوَدُ', 'antonyms', 'أَبْيَضُ'),
            (299, 'أَسْوِرَةٌ', 'synonyms', 'أَسَاوِرُ'),
        )
        for key, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t14/18\tyes\tchecked_2026-12-05\n')
        raw = original['bayna_scan_v1_300']
        self.assertEqual(raw['visual_verification']['printed_masdar_lettering'], 'إسيا')
        self.assertRegex(ledger, r'أَسِيَ\t[^\n]*\t14/18\tyes\tpending\n')
