import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTwentyTwoPartSix(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        original.update(index("entries_bayna_print22_restored_20261205", "id"))
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (468, "أَعْوَامٌ", "grammar", "ظَرْفُ زَمَانٍ"),
            (469, "أَعْوَرُ", "examples_ar", "فَأَصْبَحَ أَعْوَرَ"),
            (470, "أَعْيَادٌ", "usage_note_ar", "أَعْوَادٌ"),
            (0, "أَعْنُزٌ", "antonyms", "تُيُوسٌ"),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}' if key else 'bayna_print22_restored_20261205_001']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), raw[field] if isinstance(raw[field], str) else ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t22/26\tyes\tchecked_2026-12-06\n')
