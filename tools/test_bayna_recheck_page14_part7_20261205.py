import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageFourteenPartSeven(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        original.update(index('entries_bayna_print14_restored_20261119','id'))
        for key, word, field, marker in (
            ('bayna_scan_v1_311', 'أَشْبَاهٌ', 'synonyms', 'نَظَائِرُ'),
            ('bayna_print14_restored_20261119_001', 'أَشْبَهَ', 'grammar', 'إِشْبَاهٌ'),
            ('bayna_scan_v1_313', 'أَشْتَاتٌ', 'antonyms', 'مُجْتَمِعُونَ'),
            ('bayna_scan_v1_314', 'أَشْجَارٌ', 'grammar', 'شَجَرَتَانِ'),
        ):
            with self.subTest(word=word):
                raw = original[key]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t14/18\tyes\tchecked_2026-12-05\n')
        self.assertRegex(ledger, r'أَشْبَهُ\t[^\n]*\t\tyes\tchecked_2026-12-06\n')
