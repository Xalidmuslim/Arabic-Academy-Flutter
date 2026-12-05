import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTenPartOne(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        restored = index('entries_bayna_print09_13_restored_20261119', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (182, "أَرْجَأَ", "grammar", "أَرْجِئْ"),
            (183, "أَرْجَاءٌ", "grammar", "رَجَوَانِ"),
            (184, "أَرْجُلٌ", "additional_meanings_ar", "تَسْتَنِدُ"),
            (185, "أَرْحَامٌ", "additional_meanings_ar", "الْقَرَابَةُ"),
            (186, "أَرْحَمُ", "antonyms", "أَقْسَى"),
            (187, "أَرْدَى", "additional_meanings_ar", "أَسْقَطَهُ"),
        ]
        restore_ids = {"أَرْبَعُ": "bayna_print09_13_restored_20261119_006", "أَرْبَعَةَ عَشَرَ": "bayna_print09_13_restored_20261119_007"}
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}'] if n else restored[restore_ids[word]]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t10/14\tyes\tchecked_2026-12-05\n')
        self.assertIn("أَرْجِئْ", ' '.join(index('entries_advanced_verbs_20261025','id')['l4independent_20261025_b_057']['grammar']))
