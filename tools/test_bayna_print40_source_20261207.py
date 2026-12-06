import json
from pathlib import Path
import unicodedata
import unittest

class TestPage40(unittest.TestCase):
    def test_opening_articles_and_legacy_id(self):
        manifest=json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        new='assets/data/entries_bayna_print40_20261207.json'
        self.assertIn(new,manifest)
        rows=json.loads(Path(new).read_text())['entries']
        expected=['اِتِّحَادٌ','اِتِّخَاذٌ','اِتَّخَذَ','اِتَّزَنَ','اِتَّسَعَ']
        self.assertEqual([e['arabic'] for e in rows[:5]], [unicodedata.normalize('NFC', s) for s in expected])
        for e in rows[:5]:
            p=e['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page']),(40,44))
        self.assertIn(unicodedata.normalize('NFC', 'لَاتَّخَذْتَ'), rows[2]['examples_ar'][0])
        base=json.loads(Path('assets/data/entries_level2_13_14.json').read_text())['entries']
        e=next(e for e in base if e['id']=='l2u13_026')
        self.assertEqual(e['source_provenance']['printed_page'],40)
        self.assertTrue(e['book_references'])

    def test_right_column_completed(self):
        new=Path('assets/data/entries_bayna_print40_20261207.json')
        rows=json.loads(new.read_text())['entries']
        self.assertEqual(len(rows),8)
        self.assertEqual(len({e['id'] for e in rows}),8)
        self.assertEqual(rows[-1]['source_provenance']['cross_reference'],unicodedata.normalize('NFC','اتَّهَمَ'))
        self.assertEqual(rows[-2]['example_evidence'],['printed_source_example']*2)
        for f,id in [('entries.json','l2u03_038'),('entries_level2_09_10.json','l2u09_011'),('entries_daily_society_20261025.json','editorial_daily_society_20261025_064')]:
            e=next(e for e in json.loads(Path('assets/data',f).read_text())['entries'] if e['id']==id)
            self.assertEqual(e['source_provenance']['printed_page'],40)
            self.assertTrue(e['sources'])
