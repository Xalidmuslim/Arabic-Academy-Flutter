import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

class LexicalTerminologyReview(unittest.TestCase):
    def test_sources_and_grammatical_senses(self):
        a={x['arabic']:x for x in json.loads((ROOT/'assets/data/reviewed_articles_v1.json').read_text())['entries']}
        for w,p,n in [('مُصْطَلَحٌ',322,325),('مُعْجَمٌ',326,329)]:
            self.assertEqual((a[w].get('source_printed_page'),a[w].get('source_pdf_page')),(p,n))
            self.assertTrue(a[w]['synonyms'])
            self.assertFalse(a[w]['contrasts'])
            self.assertEqual(sum(x.get('provenance')=='printed_source_example' for x in a[w]['examples']),1)
        self.assertNotIn('source_pdf_page',a['مُفْرَدَةٌ'])
        self.assertEqual(a['مُفْرَدَةٌ']['source_text_status'],'existing_corpus_editorial_enrichment_final_i3rab_review_no_print_attribution')
        self.assertEqual(len(a['مُصْطَلَحٌ']['definition']),2)
        self.assertTrue(a['مُفْرَدَةٌ']['synonyms'])
