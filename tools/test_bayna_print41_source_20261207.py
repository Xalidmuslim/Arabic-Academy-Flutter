import json
from pathlib import Path
import unittest
import unicodedata

class TestPage41(unittest.TestCase):
    def test_right_column_opening_and_legacy_id(self):
        data=Path('assets/data')
        manifest=json.loads((data/'corpus_manifest.json').read_text())
        self.assertIn('assets/data/entries_bayna_print41_20261207.json',manifest['files'])
        rows=json.loads((data/'entries_bayna_print41_20261207.json').read_text())['entries']
        self.assertEqual([e['arabic'] for e in rows[:5]],[unicodedata.normalize('NFC',w) for w in ['اِحْتَاطَ','اِحْتَبَسَ','اِحْتِجَاجٌ','اِحْتَجَبَ','اِحْتِرَاقٌ']])
        for e,n in zip(rows,[4,1,1,2,0]):
            self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(41,45))
            self.assertEqual(e['example_evidence'].count('printed_source_example'),n)
        old=json.loads((data/'entries_verbs_social_20261025.json').read_text())['entries']
        e=next(x for x in old if x['id']=='editorial_verbs_social_20261025_063')
        self.assertEqual(e['source_provenance']['printed_page'],41)
        self.assertEqual(e['example_evidence'],['printed_source_example']*2+['editorial_example_i3rab_reviewed'])
        for file,key,number in (
            ('entries_daily_society_20261025.json','editorial_daily_society_20261025_075',0),
            ('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_035',2),
            ('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_034',2),
        ):
            e=next(x for x in json.loads((data/file).read_text())['entries'] if x['id']==key)
            self.assertEqual(e['source_provenance']['printed_page'],41)
            self.assertEqual(e['example_evidence'].count('printed_source_example'),number)

    def test_left_opening_and_original_articles(self):
        data=Path('assets/data')
        rows=json.loads((data/'entries_bayna_print41_20261207.json').read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows[5:7]], [unicodedata.normalize('NFC',w) for w in ['اِحْتَطَبَ','اِحْتَفَظَ']])
        self.assertTrue(all(x['example_evidence']==['printed_source_example']*2 for x in rows[5:7]))
        for file,key in [('entries.json','l2u02_037'),('entries_daily_society_20261025.json','editorial_daily_society_20261025_013')]:
            e=next(x for x in json.loads((data/file).read_text())['entries'] if x['id']==key)
            self.assertEqual(e['source_provenance']['printed_page'],41)

    def test_left_column_completed_and_cross_page_evidence(self):
        data=Path('assets/data')
        rows=json.loads((data/'entries_bayna_print41_20261207.json').read_text())['entries']
        self.assertEqual(len(rows),12)
        self.assertEqual(len({x['id'] for x in rows}),12)
        self.assertEqual(rows[-1]['source_provenance']['continuation'],{'printed_page':42,'pdf_page':46})
        self.assertEqual(rows[-1]['example_evidence'],['editorial_example_i3rab_reviewed']*2)
        self.assertEqual(rows[-3]['example_evidence'],['printed_source_example']*3)
        f=data/'entries_level4_draft_09_10.json'
        e=next(x for x in json.loads(f.read_text())['entries'] if x['id']=='l4u10_024')
        self.assertEqual(e['source_provenance']['printed_page'],41)
        self.assertTrue(e['book_references'])
