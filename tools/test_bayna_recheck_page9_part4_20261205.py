import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageNinePartFour(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        restored = index('entries_bayna_print09_13_restored_20261119', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (None, "أَذْوَاقٌ", "grammar", "أَفْعَالٍ"),
            (None, "آذَى", "grammar", "مُؤْذٍ"),
            (None, "أَذًى", "grammar", "أَذِيَ"),
            (172, "آرَاءٌ", "grammar", "قَلْبٌ مَكَانِيٌّ"),
            (173, "أَرَاحَ", "additional_meanings_ar", "الْمَاشِيَةَ"),
            (174, "أَرَادَ", "grammar", "أَرِدْ"),
            (175, "أَرَاضٍ", "grammar", "أَرَاضِيَ"),
            (None, "أَرَاكٌ", "grammar", "اسْمُ جِنْسٍ"),
            (None, "أَرَاكَةٌ", "grammar", "أَرَاكَتَانِ"),
        ]
        restore_ids = {word: f"bayna_print09_13_restored_20261119_{n:03}" for n, word in enumerate(("أَذْوَاقٌ", "آذَى", "أَذًى", "أَرَاكٌ", "أَرَاكَةٌ"), 1)}
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}'] if n else restored[restore_ids[word]]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t9/13\tyes\tchecked_2026-12-05\n')
        self.assertIn("أَرِدْ", ' '.join(index('entries','id')['l1u3_032']['grammar']))
