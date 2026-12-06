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
        self.assertEqual(len(rows),12)
        self.assertEqual(len({e['id'] for e in rows}),12)
        self.assertEqual(rows[7]['source_provenance']['cross_reference'],unicodedata.normalize('NFC','اتَّهَمَ'))
        self.assertEqual(rows[6]['example_evidence'],['printed_source_example']*2)
        for f,id in [('entries.json','l2u03_038'),('entries_level2_09_10.json','l2u09_011'),('entries_daily_society_20261025.json','editorial_daily_society_20261025_064')]:
            e=next(e for e in json.loads(Path('assets/data',f).read_text())['entries'] if e['id']==id)
            self.assertEqual(e['source_provenance']['printed_page'],40)
            self.assertTrue(e['sources'])

    def test_left_number_cards_and_stable_legacy_verbs(self):
        data=Path('assets/data')
        rows=json.loads((data/'entries_bayna_print40_20261207.json').read_text())['entries']
        self.assertEqual([x['id'].rsplit('_',1)[1] for x in rows[8:10]],['009','010'])
        self.assertEqual([x['example_evidence'] for x in rows[8:10]], [['printed_source_example']*2+['editorial_example_i3rab_reviewed']]*2)
        for file, key in [('entries_level2_13_14.json','l2u14_036'),('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_013')]:
            e=next(x for x in json.loads((data/file).read_text())['entries'] if x['id']==key)
            p=e['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page']),(40,44))
            self.assertEqual(e['example_evidence'][:2],['printed_source_example']*2)
            self.assertTrue(e['additional_meanings_ar'])

    def test_partial_sense_and_cross_page_evidence(self):
        data=Path('assets/data')
        rows=json.loads((data/'entries_bayna_print40_20261207.json').read_text())['entries']
        disputed, gathered=rows[10:]
        self.assertIn('partial',disputed['visual_verification']['status'])
        self.assertEqual(disputed['additional_meanings_ar'],[])
        self.assertEqual(disputed['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
        self.assertEqual(gathered['example_evidence'].count('printed_source_example'),2)
        old=json.loads((data/'entries_level3_15_16.json').read_text())['entries']
        verb=next(x for x in old if x['id']=='l3u15_027')
        self.assertEqual(verb['source_provenance']['continuation'],{'printed_page':41,'pdf_page':45})
        self.assertEqual(verb['example_evidence'],['editorial_example_i3rab_reviewed','printed_source_example','printed_source_example'])
        self.assertEqual((verb['source_provenance']['printed_page'],verb['source_provenance']['pdf_page']),(40,44))
        self.assertTrue(verb['book_references'])
