import json
from pathlib import Path
import unittest
import unicodedata

class TestPage42(unittest.TestCase):
    def test_right_column_six_headings_and_legacy_id(self):
        data=Path('assets/data')
        path='assets/data/entries_bayna_print42_20261207.json'
        self.assertIn(path,json.loads((data/'corpus_manifest.json').read_text())['files'])
        rows=json.loads(Path(path).read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows[:5]],[unicodedata.normalize('NFC',w) for w in ['اِحْتِلَالٌ','اِحْتَمَلَ','اِحْتَوَى','اِحْتِيَاجٌ','اِحْتِيَاطٌ']])
        for e,n in zip(rows,[0,4,1,0,0]):
            self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(42,46))
            self.assertEqual(e['example_evidence'].count('printed_source_example'),n)
        e=next(x for x in json.loads((data/'entries_advanced_reasoning_20261025.json').read_text())['entries'] if x['id']=='editorial_reasoning_20261025_018')
        self.assertEqual(e['source_provenance']['printed_page'],42)
        self.assertTrue(e['additional_meanings_ar'])

    def test_right_column_completed_preserving_six_legacy_ids(self):
        data=Path('assets/data')
        for file,key,n in (
            ('entries.json','l1u12_024',3),('entries.json','l1u7_011',0),
            ('entries.json','l1u7_028',2),('entries_verbs_home_20261025.json','editorial_verbs_home_20261025_031',1),
            ('entries_level2_15_16.json','l2u16_019',0),('entries_level2_15_16.json','l2u16_040',1),
        ):
            e=next(x for x in json.loads((data/file).read_text())['entries'] if x['id']==key)
            p=e['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page']),(42,46))
            self.assertEqual(e['example_evidence'].count('printed_source_example'),n)

    def test_left_opening_and_reused_id(self):
        data=Path('assets/data')
        rows=json.loads((data/'entries_bayna_print42_20261207.json').read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows[5:9]],[unicodedata.normalize('NFC',w) for w in ['اِخْتَرَقَ','اِخْتَزَنَ','اِخْتِصَارٌ','اِخْتِصَاصِيٌّ']])
        self.assertEqual([x['example_evidence'].count('printed_source_example') for x in rows[5:9]],[0,2,0,1])
        self.assertIn('not_adopted',rows[5]['visual_verification']['examples_status'])
        e=next(x for x in json.loads((data/'entries_verbs_learning_20261025.json').read_text())['entries'] if x['id']=='editorial_verbs_learning_20261025_050')
        self.assertEqual(e['example_evidence'].count('printed_source_example'),2)
        self.assertEqual(e['source_provenance']['printed_page'],42)

    def test_left_column_complete_and_no_loss_of_ids(self):
        data=Path('assets/data')
        rows=json.loads((data/'entries_bayna_print42_20261207.json').read_text())['entries']
        self.assertEqual(len(rows),13)
        self.assertEqual(len({x['id'] for x in rows}),13)
        self.assertEqual([x['arabic'] for x in rows[9:]], [unicodedata.normalize('NFC',w) for w in ['اِخْتِفَاءٌ','اِخْتِلَاجَاتٌ','اِخْتِلَاطٌ','اِخْتَلَطَ']])
        self.assertIn('treatment_example_not_adopted',rows[10]['visual_verification']['examples_status'])
        for file,key,n in (
            ('entries.json','l2u03_037',3),('entries_advanced_astronomy_20261025.json','editorial_astronomy_20261025_064',2),
            ('entries_nouns_community_20261025.json','ind_noun_community_20261026_096',0),
        ):
            e=next(x for x in json.loads((data/file).read_text())['entries'] if x['id']==key)
            self.assertEqual(e['source_provenance']['printed_page'],42)
            self.assertEqual(e['example_evidence'].count('printed_source_example'),n)
            if key=='l2u03_037':
                self.assertEqual(e['source_provenance']['continuation'],{'printed_page':43,'pdf_page':47})
