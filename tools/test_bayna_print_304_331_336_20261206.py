import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

class VerifiedEducationAndPrintConflictTest(unittest.TestCase):
    def test_scan_and_spelling_conflict_kept_separate(self):
        db=json.loads((ROOT/'assets/data/reviewed_articles_v1.json').read_text())
        a={x['arabic']:x for x in db['entries']}
        for w,p,n in [('مِثَالٌ',304,307),('مُقَرَّرٌ',331,334),('مُلَخَّصٌ',336,339)]:
            self.assertEqual((a[w].get('source_printed_page'),a[w].get('source_pdf_page')),(p,n))
            self.assertEqual(sum(x.get('provenance')=='printed_source_example' for x in a[w]['examples']),1)
            self.assertTrue(a[w]['synonyms'])
        file=a['مِلَفٌّ']
        self.assertNotIn('source_printed_page',file)
        self.assertEqual(file['print_vocalization_discrepancy']['printed_form'],'مَلَفّ')
        self.assertEqual(file['print_vocalization_discrepancy']['pdf_page'],339)
        self.assertEqual(file['source_text_status'], 'editorial_article_reviewed_with_documented_print_vocalization')
        self.assertTrue(any('مِلَفَّاتٌ' in x['ar'] for x in file['grammar']))
        rows=[s.split('\t') for s in (ROOT/'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text().splitlines()]
        self.assertTrue(any(line[0]=='مِلَفٌّ' and line[2]=='336/339' and line[-1]=='checked_2026-12-18' for line in rows))
