import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = {'مَكْتَبَةٌ': (333, 336), 'مَنْهَجٌ': (342, 345)}

class EducationalSourcesAndSensesTest(unittest.TestCase):
    def test_exact_print_confirmation_and_separate_dictionary_verification(self):
        items = json.loads((ROOT / 'assets/data/reviewed_articles_v1.json').read_text())['entries']
        lookup = {item['arabic']: item for item in items}
        rows = [line.split('\t') for line in (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text().splitlines()]
        for word, (printed, pdf) in PAGES.items():
            with self.subTest(word=word):
                item = lookup[word]
                self.assertEqual((item.get('source_printed_page'), item.get('source_pdf_page')), (printed, pdf))
                self.assertEqual(len(item['definition']), 2)
                self.assertTrue(item['synonyms'])
                self.assertTrue(any(r[0] == word and r[2] == f'{printed}/{pdf}' and r[4] == 'checked_2026-12-06' for r in rows))
        item = lookup['مَرْجِعٌ']
        self.assertNotIn('source_pdf_page', item)
        self.assertNotIn('visual_verification', item)
        self.assertEqual(item['source_text_status'], 'existing_corpus_editorial_enrichment_final_i3rab_review_no_print_attribution')
        self.assertGreaterEqual(len(item['definition']), 3)
