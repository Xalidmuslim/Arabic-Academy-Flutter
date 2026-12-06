import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTwentyFivePartOne(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (524, 'أَفْكَارٌ', 'grammar', 'فِكَرٍ'),
            (525, 'إِفْلَاتٌ', 'antonyms', 'إِمْسَاكٌ'),
            (526, 'إِفْلَاسٌ', 'synonyms', 'إِعْسَارٌ'),
            (527, 'أَفْلَتَ', 'grammar', 'مُفْلِتٌ'),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), raw[field] if isinstance(raw[field], str) else ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t25/29\tyes\tchecked_2026-12-06\n')

                spans = overlay[word]['examples']
                self.assertEqual([i for i, row in enumerate(spans)
                                  if row.get('provenance') == 'printed_source_example'],
                                 [0] if key == 527 else [])
        home = index('entries_verbs_home_20261025', 'id')['editorial_verbs_home_20261025_081']
        self.assertEqual(home['arabic'], 'أَفْلَتَ')
        self.assertNotIn('source_provenance', home)
        self.assertFalse(home['sources'])
