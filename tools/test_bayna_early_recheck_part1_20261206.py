import json
from pathlib import Path
import unicodedata
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'
N = lambda s: unicodedata.normalize("NFC", s)


class EarlyRecheckPartOne(unittest.TestCase):
    def test_detached_forms_keep_ids_and_are_distinct_from_print(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        for key, word, printed, page, grammar in (
            (7, "أَبْغَضَ", "أَبْغَضُ", 6, "مُبْغِضٌ"),
            (32, "أَثِمَ", "إِثْمٌ", 7, "مَأْثَمٌ"),
            (47, "أَجَرَ", "أَجَّرَ", 8, "يَأْجِرُ"),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], N(word))
                source = raw["source_provenance"]
                self.assertIsNone(source["pdf_page"])
                self.assertIsNone(source["printed_page"])
                history = source["misattribution_history"]
                self.assertEqual((history["pdf_page"], history["printed_page"], history["printed_headword"]),
                                 (page, page - 4, N(printed)))
                self.assertIn(N(grammar), " ".join(raw['grammar']))
                item = overlay[N(word)]
                self.assertIsNone(item["source_pdf_page"])
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in item["examples"]])
                self.assertTrue(all(r.get('provenance') != 'printed_source_example' for r in item['examples']))
                self.assertRegex(ledger, rf'{N(word)}\t[^\n]*\t\tyes\tchecked_2026-12-06\n')
        self.assertEqual(overlay[N("أَجَّرَ")]["source_existing_corpus_id"], "l1u3_031")
        self.assertEqual(overlay[N("أَجَّرَ")]["source_pdf_page"], 8)
