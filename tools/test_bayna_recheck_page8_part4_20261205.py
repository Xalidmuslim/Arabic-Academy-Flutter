import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageEightPartFour(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        restored = index('entries_bayna_print04_08_restored_20261118', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (151, "إِدْخَالٌ", "antonyms", "إِلْغَاءٌ"),
            (152, "أَدْخَلَ", "additional_meanings_ar", "تَعْدِيلَاتٍ"),
            (153, "أَدْخِنَةٌ", "grammar", "دَوَاخِينُ"),
            (154, "إِدْرَاكٌ", "additional_meanings_ar", "الْبُلُوغُ"),
            (155, "أَدْرَكَ", "grammar", "أَدْرِكْ"),
            (156, "أَدْعِيَةٌ", "grammar", "أَفْعِلَةٍ"),
            (157, "أَدْنَى", "antonyms", "أَبْعَدُ"),
            (158, "أَدْوَاءٌ", "grammar", "د و ء"),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}'] if n else restored['bayna_print04_08_restored_20261118_009']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t8/12\tyes\tchecked_2026-12-05\n')
        self.assertIn("أَدْرِكْ", ' '.join(index('entries_verbs_learning_20261025','id')['editorial_verbs_learning_20261025_007']['grammar']))
