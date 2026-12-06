import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTwentyFourPartThree(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (508, 'أَفْرَجَ', 'grammar', 'مُفْرَجٌ عَنْهُ'),
            (509, 'أَفْرَطَ', 'antonyms', 'فَرَّطَ'),
            (510, 'أَفْرَغَ', 'synonyms', 'صَبَّ'),
            (511, 'أَفْزَعَ', 'additional_meanings_ar', 'أَغَاثَ'),
            (512, 'أَفْسَدَ', 'antonyms', 'أَصْلَحَ'),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), raw[field] if isinstance(raw[field], str) else ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t24/28\tyes\tchecked_2026-12-06\n')

                spans = overlay[word]['examples']
                counts = {508:1,509:2,510:2,511:1,512:2}
                self.assertEqual([i for i, row in enumerate(spans)
                                  if row.get('provenance') == 'printed_source_example'],
                                 list(range(counts[key])))
        home = index('entries_verbs_home_20261025', 'id')['editorial_verbs_home_20261025_046']
        self.assertEqual(home['arabic'], 'أَفْرَغَ')
        self.assertNotIn('source_provenance', home)
        self.assertFalse(home['sources'])
