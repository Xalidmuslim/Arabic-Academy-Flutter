import json
from pathlib import Path
import unittest
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageFivePartOne(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        restored = index('entries_bayna_print04_08_restored_20261118', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        for raw, word, field, marker in [
            (restored['bayna_print04_08_restored_20261118_001'], 'أَجْهَلُ', 'synonyms', 'أَقَلُّ عِلْمًا'),
            (original['bayna_scan_v1_067'], 'أَجْوِبَةٌ', 'synonyms', 'رُدُودٌ'),
            (original['bayna_scan_v1_068'], 'أَجْوَفُ', 'examples_ar', 'بَاعَ'),
            (restored['bayna_print04_08_restored_20261118_002'], 'أَجْيَالٌ', 'synonyms', 'قُرُونٌ'),
        ]:
            with self.subTest(word=word):
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertTrue(all(unicodedata.is_normalized('NFC', s) for s in raw['examples_ar']))
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t5/9\tyes\tchecked_2026-12-05\n')
