import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class LexicalEvidenceAndLearningLevels(unittest.TestCase):
    def test_print_evidence_and_contextual_opposites(self):
        db = json.loads((ROOT/'assets/data/reviewed_articles_v1.json').read_text())
        a = {e['arabic']: e for e in db['entries']}
        for word, pair in {'مَوْسُوعَةٌ': (345,348), 'مُتَقَدِّمٌ': (303,306)}.items():
            with self.subTest(word=word):
                self.assertEqual((a[word].get('source_printed_page'), a[word].get('source_pdf_page')), pair)
                self.assertEqual(sum(e.get('provenance') == 'printed_source_example' for e in a[word]['examples']), 1)
        for word in ('مُبْتَدِئٌ', 'مُتَعَلِّمٌ'):
            self.assertNotIn('source_printed_page', a[word])
            self.assertEqual(a[word]['source_text_status'], 'existing_corpus_editorial_enrichment_final_i3rab_review_no_print_attribution')
        self.assertIn('مُتَقَدِّمٌ', a['مُبْتَدِئٌ']['contrasts'][0]['ar'])
        self.assertIn('مُتَأَخِّرٌ', a['مُتَقَدِّمٌ']['contrasts'][0]['ar'])
        self.assertFalse(a['مُتَعَلِّمٌ']['contrasts'])
