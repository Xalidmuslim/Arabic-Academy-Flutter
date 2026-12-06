import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

class FinalFourEducationPrintSourcesTest(unittest.TestCase):
    def test_sources_plural_and_print_evidence(self):
        items=json.loads((ROOT/'assets/data/reviewed_articles_v1.json').read_text())
        a={x['arabic']:x for x in items['entries']}
        for w,p,n,form in [('نَتِيجَةٌ',352,355,'نَتَائِجُ'),('نَدْوَةٌ',354,357,'نَدَوَاتٌ'),('وَاجِبٌ',373,376,'وَاجِبَاتٌ'),('وَرْشَةٌ',377,380,'وِرَشٌ')]:
            with self.subTest(word=w):
                self.assertEqual((a[w].get('source_printed_page'),a[w].get('source_pdf_page')),(p,n))
                self.assertTrue(any(form in x['ar'] for x in a[w]['grammar']))
                self.assertEqual(sum(x.get('provenance')=='printed_source_example' for x in a[w]['examples']),1)
                self.assertTrue(a[w]['synonyms'])
        self.assertTrue(a['وَاجِبٌ']['contrasts'])
