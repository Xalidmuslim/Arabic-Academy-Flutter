"""Printed p. 217 right tail preserves nominal, verbal and plural distinctions."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print217RightTailTest(unittest.TestCase):
    def test_scoped_restored_ids_and_preserved_variants(self):
        chunk='entries_bayna_print217_right_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(217,221,'right'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print217_20261215_{i}',n(h)) for i,h in enumerate(['طَلَبَةٌ','طَلْحٌ'],270)])
        self.assertEqual(rows[0]['source_provenance']['cross_reference'],n('طَالِبٌ'))
        divorce=get('entries.json','l2u03_025')
        request=get('entries_daily_society_20261025.json','editorial_daily_society_20261025_056')
        verb=get('entries.json','l1u5_028')
        for row in (divorce,request,verb,*rows):
            self.assertEqual(row['source_provenance']['print_segment'],'right_tail')
            self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
        self.assertEqual(divorce['source_provenance']['quran_reference'],'2:229')
        self.assertTrue(divorce['examples_ar'][1].endswith(n('بِإِحْسَانٍ﴾')))
        self.assertEqual([request['arabic'],verb['arabic']],list(map(n,['طَلَبٌ','طَلَبَ'])))
        self.assertIn('Ibn Majah 224',request['source_provenance']['hadith_reference'])
        self.assertEqual(get('entries_nouns_commerce_20261025.json',
                             'ind_noun_commerce_20261026_014')['arabic'],n('طَلَبٌ'))
