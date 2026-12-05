import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageElevenPartFour(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (230, "أَزَاحَ", "grammar", "أَزِحْ"),
            (231, "أَزَالَ", "additional_meanings_ar", "أَبْعَدَ"),
            (232, "إِزَالَةٌ", "synonyms", "مَحْوٌ"),
            (233, "أَزْرٌ", "synonyms", "قُوَّةٌ"),
            (234, "أَزْرَقُ", "grammar", "زُرْقٌ"),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t11/15\tyes\tchecked_2026-12-05\n')
        alias = index('entries_level2_09_10', 'id')['l2u10_024']
        self.assertIn("أَزَالَتِ الْمَرْأَةُ الْبُقْعَةَ.", alias['examples_ar'])
