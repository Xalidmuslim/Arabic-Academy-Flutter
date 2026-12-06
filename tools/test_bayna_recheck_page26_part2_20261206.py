import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTwentySixPartTwo(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (553, 'أَقْصَى', 'grammar', 'قُصْوَى'),
            (554, 'أَقْطَارٌ', 'grammar', 'قُطْرٍ'),
            (555, 'أَقْعَدَ', 'grammar', 'مُقْعِدٌ'),
            (556, 'أَقْفَاصٌ', 'usage_note_ar', 'قَفْصِ الصَّدْرِ'),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), raw[field] if isinstance(raw[field], str) else ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                page = "" if key == 553 else "26/30"
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t{page}\tyes\tchecked_2026-12-06\n')
                if key == 553:
                    self.assertIsNone(raw["source_provenance"]["pdf_page"])
                    self.assertEqual(raw["source_provenance"]["misattribution_history"]["printed_headword"],
                                     "أَقْصَى")

                spans = overlay[word]['examples']
                self.assertEqual([i for i, row in enumerate(spans)
                                  if row.get('provenance') == 'printed_source_example'],
                                 {555: [0, 1]}.get(key, []))
                if key == 553:
                    self.assertEqual(raw["source_provenance"]["misattribution_history"]["printed_part_of_speech"], "verb")
