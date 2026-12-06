import json
from pathlib import Path
import unittest
import unicodedata

class TestPage43(unittest.TestCase):
    def test_right_column_and_legacy_ids(self):
        data=Path('assets/data')
        path='assets/data/entries_bayna_print43_20261207.json'
        self.assertIn(path,json.loads((data/'corpus_manifest.json').read_text())['files'])
        rows=json.loads(Path(path).read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows[:6]],[unicodedata.normalize('NFC',w) for w in ['اِخْضَلَّ','اِدَّعَى','اِرْتَابَ','اِرْتَاعَ','اِرْتَبَطَ','اِرْتَدَّ']])
        for e,n in zip(rows,[1,2,3,1,3,5]):
            self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(43,47))
            self.assertEqual(e['example_evidence'].count('printed_source_example'),n)
        self.assertEqual(rows[0]['example_evidence'][1],'printed_related_form_narrative_wording_verified')
        self.assertEqual(rows[5]['source_provenance']['continuation']['column'],'left')
        for file,key in [('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_041'),('entries_nouns_education_20261025.json','ind_noun_education_20261025_098')]:
            e=next(x for x in json.loads((data/file).read_text())['entries'] if x['id']==key)
            self.assertEqual(e['source_provenance']['printed_page'],43)
