import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = {'حِصَّةٌ': (119, 123, 2), 'دَرَجَةٌ': (141, 145, 3), 'شَهَادَةٌ': (194, 198, 4)}


class VerifiedEducationalHeadwordTest(unittest.TestCase):
    def test_exact_print_pages_without_merging_senses(self):
        items = json.loads((ROOT / 'assets/data/reviewed_articles_v1.json').read_text())['entries']
        lookup = {item['arabic']: item for item in items}
        rows = [line.split('\t') for line in (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text().splitlines()]
        for word, (printed, pdf, senses) in PAGES.items():
            with self.subTest(word=word):
                item = lookup[word]
                self.assertEqual((item.get('source_printed_page'), item.get('source_pdf_page')), (printed, pdf))
                self.assertEqual(len(item['definition']), senses)
                self.assertTrue(item['synonyms'])
                self.assertEqual(sum(f.get('provenance') == 'printed_source_example' for f in item['examples']), 1)
                self.assertTrue(any(r[0] == word and r[2] == f'{printed}/{pdf}' and r[4] == 'checked_2026-12-06' for r in rows))
        self.assertFalse(lookup['حِصَّةٌ']['contrasts'])
        self.assertFalse(lookup['دَرَجَةٌ']['contrasts'])
        self.assertEqual(len(lookup['شَهَادَةٌ']['contrasts']), 1)
        self.assertIn('غَيْبٌ', lookup['شَهَادَةٌ']['contrasts'][0]['ar'])
