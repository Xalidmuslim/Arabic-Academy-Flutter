import csv
import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'assets/data'
nfc=lambda s:normalize('NFC',s)

class RecheckPage24PartTwo(unittest.TestCase):
    def test_scoped_word_and_provenance(self):
        def index(path,key):
            return {r[key]: r for r in json.loads((DATA/path).read_text())['entries']}
        original=index('entries_bayna_scan_verified_20261112.json','id')
        overlay=index('reviewed_articles_v1.json','arabic')
        with (ROOT/'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').open() as stream:
            ledger={r['headword_nfc']:r for r in csv.DictReader(stream,delimiter='\t')}
        for i, marker, field in (
          (503,'أَقْبَحُ','synonyms'),(504,'فَصَائِلُ','additional_meanings_ar'),
          (505,'وَاحِدًا وَاحِدًا','additional_meanings_ar'),(506,'تَفْرِيطٌ','antonyms'),(507,'الصَّهْرِ','additional_meanings_ar')
        ):
            with self.subTest(id=i):
                row=original[f'bayna_scan_v1_{i}']; word=row['arabic']; view=overlay[word]
                self.assertIn(nfc(marker),' '.join(row[field]))
                expected_examples = [e['ar'] for e in view['examples']]
                if i == 505:
                    expected_examples.append(nfc('كَمْ أَفْرَادُ الْأُسْرَةِ؟'))
                    self.assertEqual(row['example_evidence'][-1], 'printed_textbook_example')
                self.assertEqual(row['examples_ar'], expected_examples)
                self.assertEqual(ledger[word]['recheck_status'],'checked_2026-12-06')
                if i == 503:
                    self.assertEqual(word,'أَفْحَشُ')
                    self.assertIsNone(row['source_provenance']['pdf_page'])
                    self.assertIsNone(view['source_pdf_page'])
                    self.assertEqual(view['misattribution_history']['printed_headword'],'أَفْحَشَ')
                    self.assertEqual(ledger[word]['historical_print_pdf'],'')
                else:
                    self.assertEqual(view['source_pdf_page'],28)
