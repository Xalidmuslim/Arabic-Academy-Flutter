import json
from pathlib import Path
import unicodedata
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'
N = lambda s: unicodedata.normalize("NFC", s)


class EarlyRecheckPartTwo(unittest.TestCase):
    def test_detached_forms_keep_ids_and_are_distinct_from_print(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        for key, word, printed, page, grammar in (
            (204, "أَرْذَالٌ", "أَرْذَل", 14, "رَذْلٍ"),
            (276, "إِسْكَانٌ", "إِسْكَاف", 17, "إِفْعَالٍ"),
            (286, "أَسْمَعَ", "أَسْمَعُ", 17, "مُسْمِعٌ"),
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
        row = index("entries_advanced_arabic_linguistics_20261025", "id")["editorial_linguistics_20261025_024"]
        self.assertEqual(row["arabic"], "إِسْكَانٌ")
        self.assertNotIn("source_provenance", row)
