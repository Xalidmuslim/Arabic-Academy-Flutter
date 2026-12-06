import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageThirteenPartSeven(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        restored = index('entries_bayna_scan_restored_print_20261114', 'id')
        expected = (
            (original['bayna_scan_v1_285'], 'أَسْمَرُ', 'usage_note_ar', 'رَمَادِيٌّ'),
            (restored['bayna_scan_print_restored_20261114_001'], 'أَسْمَعُ', 'antonyms', 'أَضْعَفُ سَمْعًا'),
        )
        for raw, word, field, marker in expected:
            with self.subTest(word=word):
                self.assertEqual(raw['arabic'], word)
                value = raw[field]
                self.assertIn(nfc(marker), value if isinstance(value, str) else ' '.join(value))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t13/17\tyes\tchecked_2026-12-05\n')
        self.assertRegex(ledger, r'أَسْمَعَ\t[^\n]*\t\tyes\tchecked_2026-12-06\n')
