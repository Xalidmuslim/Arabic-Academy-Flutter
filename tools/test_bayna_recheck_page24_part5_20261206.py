import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTwentyFourPartFive(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (517, 'إِفْطَارٌ', 'antonyms', 'إِمْسَاكٌ'),
            (518, 'أَفْطَرَ', 'grammar', 'مُفْطِرٌ'),
            (519, 'أَفْعَالٌ', 'additional_meanings_ar', 'الِاصْطِلَاحِ النَّحْوِيِّ'),
            (520, 'أَفْعَى', 'grammar', 'مَقْصُورٌ'),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), raw[field] if isinstance(raw[field], str) else ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t24/28\tyes\tchecked_2026-12-06\n')

                spans = overlay[word]['examples']
                counts = {517:0,518:3,519:0,520:1}
                self.assertEqual([i for i, row in enumerate(spans)
                                  if row.get('provenance') == 'printed_source_example'],
                                 list(range(counts[key])))
        entry = index('entries', 'id')['l1u16_014']
        self.assertEqual(entry['book_reference']['chapter'], 16)
        self.assertFalse(entry['sources'])
