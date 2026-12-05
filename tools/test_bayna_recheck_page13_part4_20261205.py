import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageThirteenPartFour(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        restored = index('entries_bayna_print09_13_restored_20261119', 'arabic')
        original.update(restored)
        expected = (
            (275, 'إِسْكَافِيٌّ', 'synonyms', 'إِسْكَافٌ'),
            ('إِسْكَافٌ', 'إِسْكَافٌ', 'synonyms', 'إِسْكَافِيٌّ'),
            (277, 'أَسْلَاكٌ', 'grammar', 'سُلُوكٌ'),
            (278, 'إِسْلَامٌ', 'examples_ar', 'غَيْرَ الْإِسْلَامِ دِينًا'),
        )
        for key, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}' if isinstance(key, int) else key]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t13/17\tyes\tchecked_2026-12-05\n')
        unsupported = original['bayna_scan_v1_276']
        self.assertEqual(unsupported['arabic'], 'إِسْكَانٌ')
        self.assertEqual(unsupported['visual_verification']['status'], 'source_headword_mismatch_requires_relocation')
