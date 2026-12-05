import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageSevenPartThree(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (123, 'إِخْرَاجٌ', 'additional_meanings_ar', 'الْمَسْرَحِ'),
            (124, 'أَخْرَجَ', 'grammar', 'أَخْرِجْ'),
            (125, 'آخِرَةٌ', 'antonyms', 'الدُّنْيَا'),
            (126, 'أَخْرَسُ', 'grammar', 'خُرْسٌ'),
            (127, 'أُخْرَى', 'grammar', 'أُخَرُ'),
            (128, 'أَخْضَرُ', 'grammar', 'خُضْرٌ'),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t7/11\tyes\tchecked_2026-12-05\n')
        alias = index('entries','id')['l1u9_032']
        self.assertIn('خُضْرٌ', ' '.join(alias['grammar']))
        self.assertEqual(alias['examples_ar'], ['أُحِبُّ اللَّوْنَ الْأَخْضَرَ.'])
