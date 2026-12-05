import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageEightPartTwo(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        restored = index('entries_bayna_print04_08_restored_20261118', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (141, "أَخْيَارٌ", "antonyms", "أَشْرَارٌ"),
            (142, "أَخِيرٌ", "additional_meanings_ar", "حَدِيثًا"),
            (143, "أَدَاءٌ", "additional_meanings_ar", "كَيْفِيَّةُ"),
            (144, "آدَابٌ", "additional_meanings_ar", "الْفَلْسَفَةِ"),
            (145, "أَدَاةٌ", "additional_meanings_ar", "نَحْوِيَّةً"),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}'] if n else restored['bayna_print04_08_restored_20261118_009']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t8/12\tyes\tchecked_2026-12-05\n')
        taught = index("entries_level4_draft_03_04", "id")["l4draft03_024"]
        self.assertIn("أَدَّى", " ".join(taught["grammar"]))
        self.assertEqual(taught["examples_ar"], ["تَحَسَّنَ أَدَاءُ النِّظَامِ."])
