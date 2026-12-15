"""Printed p. 218 closes with distinct time, length and building terms."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print218LeftTailTest(unittest.TestCase):
    def test_scoped_restored_ids_and_preserved_variants(self):
        chunk='entries_bayna_print218_left_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(218,222,'left'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print218_20261215_{i}',n(h)) for i,h in enumerate(['طِوَالٌ','طَوَالَ','طَوَاوِيسُ','طُوبَةٌ'],287)])
        self.assertEqual(rows[0]['source_provenance']['cross_reference'],n('طَوِيلٌ'))
        self.assertIn(n('ظَرْفَ زَمَانٍ'),rows[1]['grammar'][0])
        self.assertEqual(rows[2]['source_provenance']['cross_reference'],n('طَاوُوسٌ'))
        self.assertIn(n('طُوبٌ'),rows[3]['grammar'][0])
        source=get('entries.json','l1u14_004')
        self.assertEqual(source['source_provenance']['cross_reference'],n('طَافَ'))
        self.assertEqual(source['arabic'],n('طَوَافٌ'))
