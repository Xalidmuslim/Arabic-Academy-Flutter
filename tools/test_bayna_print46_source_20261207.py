import json
from pathlib import Path
import unittest
import unicodedata as ud

class Print46(unittest.TestCase):
    p=Path('assets/data')
    def row(self,fn,key):
        return next(e for e in json.loads((self.p/fn).read_text())['entries'] if e['id']==key)

    def test_right_opening_and_stable_existing_ids(self):
        f=self.p/'entries_bayna_print46_20261207.json'
        self.assertIn(str(f),json.loads((self.p/'corpus_manifest.json').read_text())['files'])
        rows=json.loads(f.read_text())['entries'][:4]
        self.assertEqual([e['arabic'] for e in rows],[ud.normalize('NFC',x) for x in ['اِسْتَعْذَبَ','اِسْتِعْمَارٌ','اِسْتَعْمَرَ','اِسْتَعْمَلَ']])
        self.assertEqual(rows[0]['example_evidence'],['printed_source_example','external_primary_source_excerpt_i3rab_reviewed','editorial_example_i3rab_reviewed'])
        self.assertIn('يُسْتَعْذَبُ لَهُ الْمَاءُ',rows[0]['examples_ar'][1])
        self.assertEqual(rows[1]['source_provenance']['cross_reference'],'اسْتَعْمَرَ')
        for fn,key in [('entries_level3_01_02.json','l3u02_029'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_065'),('entries_level4_draft_07_08.json','l4draft07_032')]:
            e=self.row(fn,key)
            self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(46,50))
            self.assertEqual(e['example_evidence'][-1],'editorial_example_i3rab_reviewed')
