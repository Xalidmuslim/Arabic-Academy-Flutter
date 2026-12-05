import json
from pathlib import Path
import unittest
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageFivePartTwo(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        restored = index('entries_bayna_print04_08_restored_20261118', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (69, 'أَجِيرٌ', 'grammar', 'أَجِيرَةٌ'),
            (70, 'أَحَادِيثُ', 'grammar', 'أَفَاعِيلَ'),
            (71, 'أَحَاطَ', 'grammar', 'أَحِطْ'),
            (72, 'أَحَبَّ', 'antonyms', 'كَرِهَ'),
            (73, 'أَحِبَّةٌ', 'grammar', 'أَفْعِلَةٍ'),
            (74, 'أَحْجَارٌ', 'grammar', 'حِجَارَةٌ'),
            (75, 'أَحْجَمَ', 'antonyms', 'أَقْدَمَ'),
            (None, 'آحَادٌ', 'synonyms', 'أَفْرَادٌ'),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}'] if n else restored['bayna_print04_08_restored_20261118_003']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                for raw_key, overlay_key in [('grammar','grammar'),('synonyms','synonyms'),('examples_ar','examples')]:
                    self.assertEqual(raw[raw_key], [r['ar'] for r in overlay[word][overlay_key]])
                self.assertTrue(all(unicodedata.is_normalized('NFC', s) for s in raw['examples_ar']))
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t5/9\tyes\tchecked_2026-12-05\n')
        for file, card in [('entries','l1u8_022'),('entries_verbs_social_20261025','editorial_verbs_social_20261025_048')]:
            alias = index(file, 'id')[card]
            self.assertEqual(alias['arabic'], 'أَحَبَّ')
            self.assertIn('أَحْبِبْ', ' '.join(alias['grammar']))
