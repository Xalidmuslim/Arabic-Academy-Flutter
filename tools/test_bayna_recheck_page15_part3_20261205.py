import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageFifteenPartThree(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (324, "أَشْرَفَ", "grammar", "أَشْرِفْ"),
            (325, "أَشْرَقَ", "antonyms", "غَرَبَتْ"),
            (326, "إِشْعَالٌ", "antonyms", "إِطْفَاءٌ"),
            (327, "أَشِعَّةٌ", "grammar", "شُعُعٌ"),
            (328, "أَشْعَلَ", "antonyms", "أَطْفَأَ"),
            (329, "أَشْغَالٌ", "grammar", "شُغُلٍ"),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t15/19\tyes\tchecked_2026-12-05\n')

    def test_printed_sentences_are_distinct_from_teaching_examples(self):
        rows = {r['arabic']: r for r in json.loads(
            (DATA / 'reviewed_articles_v1.json').read_text())['entries']}
        expected = {'أَشْرَفَ': (3, 4), 'أَشْرَقَ': (2,), 'أَشْعَلَ': (2,)}
        for word, indices in expected.items():
            with self.subTest(word=word):
                actual = tuple(i for i, row in enumerate(rows[word]['examples'])
                               if row.get('provenance') == 'printed_source_example')
                self.assertEqual(indices, actual)
