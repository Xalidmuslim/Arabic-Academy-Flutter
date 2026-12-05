import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageFivePartFour(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (80, 'أَحْرَارٌ', 'grammar', 'حَرَائِرُ'),
            (81, 'إِحْرَاقٌ', 'synonyms', 'حَرْقٌ'),
            (82, 'أَحْرَقَ', 'grammar', 'أَحْرِقْ'),
            (83, 'أَحْرُفٌ', 'additional_meanings_ar', 'النَّحْوِ'),
            (84, 'أَحْرَمَ', 'antonyms', 'أَحَلَّ'),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t5/9\tyes\tchecked_2026-12-05\n')
        alias = index('entries','id')['l1u14_016']
        self.assertIn('أَحْرِمْ', ' '.join(alias['grammar']))
        self.assertEqual(sum('\t5/9\tyes\tchecked_2026-12-05' in r for r in ledger.splitlines()), 24)
