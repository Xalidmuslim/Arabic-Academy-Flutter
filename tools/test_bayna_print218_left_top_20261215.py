"""Printed p. 218 upper left: five forms kept separate by the scan."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print218LeftTopTest(unittest.TestCase):
    def test_scoped_restored_ids_and_preserved_variants(self):
        chunk='entries_bayna_print218_left_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(218,222,'left'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print218_20261215_{i}',n(h)) for i,h in enumerate(['طَنْطَنَ','طَهَا','طَهُرَ'],280)])
        self.assertIn(n('يُطَنْطِنُ'),rows[0]['grammar'][0])
        self.assertIn(n('يَطْهُو'),rows[1]['grammar'][0])
        self.assertIn(n('يَطْهُرُ'),rows[2]['grammar'][0])
        x=get('entries_level2_09_10.json','l2u10_022')
        self.assertEqual(x['arabic'],n('طَهَّرَ'))
        self.assertEqual(x['source_provenance']['quran_reference'],'33:33')
        self.assertTrue(x['examples_ar'][0].endswith(n('وَيُطَهِّرَكُمْ تَطْهِيرًا﴾')))
        x=get('entries_level2_09_10.json','l2u10_001')
        self.assertEqual(x['arabic'],n('طَهَارَةٌ'))
        self.assertEqual(x['source_provenance']['printed_page'],218)
        self.assertEqual(x['example_evidence'][0],'printed_source_example')
