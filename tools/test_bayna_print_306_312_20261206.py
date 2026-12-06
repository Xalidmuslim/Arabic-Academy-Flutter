import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class LectureTeacherReviewPrintEvidence(unittest.TestCase):
    def test_exact_sources_and_senses(self):
        d = json.loads((ROOT/'assets/data/reviewed_articles_v1.json').read_text())
        a = {e['arabic']:e for e in d['entries']}
        for w, (p,n) in {'مُحَاضَرَةٌ':(306,309), 'مُدَرِّسٌ':(310,313), 'مُرَاجَعَةٌ':(312,315)}.items():
            with self.subTest(word=w):
                self.assertEqual((a[w].get('source_printed_page'), a[w].get('source_pdf_page')), (p,n))
                self.assertEqual(sum(x.get('provenance')=='printed_source_example' for x in a[w]['examples']),1)
                self.assertFalse(a[w]['contrasts'])
                self.assertTrue(a[w]['synonyms'])
        self.assertEqual(len(a['مُرَاجَعَةٌ']['definition']),4)
