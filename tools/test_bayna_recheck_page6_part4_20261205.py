import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageSixPartFour(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (107, 'أَحْمَى', 'grammar', 'أَحْمِ'),
            (108, 'أَحْوَالٌ', 'synonyms', 'أَوْضَاعٌ'),
            (109, 'أَحْيَا', 'additional_meanings_ar', 'النَّبَاتَ'),
            (110, 'أَحْيَانٌ', 'grammar', 'ظَرْفٌ'),
            (111, 'أَخٌ', 'grammar', 'أَخَاكَ'),
            (112, 'إِخَاءٌ', 'antonyms', 'عَدَاوَةٌ'),
            (113, 'أَخَادِيدُ', 'grammar', 'أَفَاعِيلَ'),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t6/10\tyes\tchecked_2026-12-05\n')
        alias = index('entries','id')['demo15']
        self.assertIn('أَخَاكَ', ' '.join(alias['grammar']))
        self.assertEqual(alias['examples_ar'][0], 'أَخِي يَدْرُسُ فِي الْمَدْرَسَةِ.')
        alias = index('entries_level3_09_10','id')['l3u09_024']
        self.assertIn('عَدَاوَةٌ', ' '.join(alias['antonyms']))
        self.assertEqual(sum('\t6/10\tyes\tchecked_2026-12-05' in r for r in ledger.splitlines()), 29)
