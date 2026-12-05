import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageSevenPartTwo(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (119, 'أَخَذَ', 'grammar', 'خُذْ'),
            (120, 'آخِرٌ', 'additional_meanings_ar', 'الْقِيَامَةِ'),
            (121, 'آخَرُ', 'grammar', 'مَمْنُوعٌ مِنَ الصَّرْفِ'),
            (122, 'أَخَّرَ', 'grammar', 'أَخِّرْ'),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t7/11\tyes\tchecked_2026-12-05\n')
        legacy = index('entries','id')
        self.assertIn('مَمْنُوعٌ', ' '.join(legacy['l1u3_023']['grammar']))
        self.assertIn('أَخِّرْ', ' '.join(legacy['l1u4_022']['grammar']))
