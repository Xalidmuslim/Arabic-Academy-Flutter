import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageSevenPartOne(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        restored = index('entries_bayna_print04_08_restored_20261118', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (114, 'أَخَافَ', 'grammar', 'أَخِفْ'),
            (115, 'أَخْبَارٌ', 'additional_meanings_ar', 'النَّحْوِ'),
            (116, 'أَخْبَرَ', 'grammar', 'أَخْبِرْ'),
            (117, 'أُخْتٌ', 'grammar', 'أُخْتَانِ'),
            (118, 'أُخْدُودٌ', 'grammar', 'أُفْعُولٍ'),
            (None, 'آخِذٌ', 'additional_meanings_ar', 'لَائِمٌ'),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}'] if n else restored['bayna_print04_08_restored_20261118_007']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t7/11\tyes\tchecked_2026-12-05\n')
        alias = index('entries','id')['demo16']
        self.assertIn('أُخْتَانِ', ' '.join(alias['grammar']))
        self.assertEqual(alias['examples_ar'][0], 'أُخْتِي طَالِبَةٌ.')
