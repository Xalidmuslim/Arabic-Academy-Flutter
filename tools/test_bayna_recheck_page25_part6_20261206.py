import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTwentyFivePartSix(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (543, 'أَقْدَرُ', 'grammar', 'مَمْنُوعٌ'),
            (544, 'أَقْدَمَ', 'antonyms', 'أَحْجَمَ'),
            (545, 'أَقَرَّ', 'antonyms', 'أَنْكَرَ'),
            (546, 'أَقْرَأَ', 'grammar', 'مُقْرِئٌ'),
            (547, 'أَقْرَضَ', 'grammar', 'وَقَرْضٌ'),
            (548, 'أَقْرَانٌ', 'grammar', 'قِرْنٍ'),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), raw[field] if isinstance(raw[field], str) else ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                page = "" if key in (543, 548) else "25/29"
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t{page}\tyes\tchecked_2026-12-06\n')
                if key in (543, 548):
                    self.assertIsNone(raw["source_provenance"]["pdf_page"])
                    self.assertEqual(raw["source_provenance"]["misattribution_history"]["printed_headword"],
                                     {543: "أَقْدَرَ", 548: "أَقْزَامٌ"}[key])

                spans = overlay[word]['examples']
                self.assertEqual([i for i, row in enumerate(spans)
                                  if row.get('provenance') == 'printed_source_example'],
                                 {544: [0], 545: [0, 1], 546: [0, 1], 547: [0, 1]}.get(key, []))
