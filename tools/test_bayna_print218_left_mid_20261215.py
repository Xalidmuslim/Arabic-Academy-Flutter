"""Printed p. 218 left middle: plural-only lemma pointers and stable IDs."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print218LeftMidTest(unittest.TestCase):
    def test_scoped_restored_ids_and_preserved_variants(self):
        chunk='entries_bayna_print218_left_mid_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(218,222,'left'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print218_20261215_{i}',n(h)) for i,h in enumerate(['طَوَائِفُ','طَوَاحِينُ','طَوَاعِينُ','طَوَاغِيتُ'],283)])
        self.assertEqual(rows[0]['source_provenance']['cross_reference'],n('طَائِفَةٌ'))
        self.assertEqual(rows[2]['source_provenance']['cross_reference'],n('طَاعُونٌ'))
        self.assertEqual(rows[3]['source_provenance']['cross_reference'],n('طَاغُوتٌ'))
        self.assertIn(n('طَاحُونٌ'),rows[1]['grammar'][0])
        self.assertIn(n('طَاحُونَةٌ'),rows[1]['grammar'][0])
        old=get('entries_bayna_textbook_v1u12_20261209.json','bayna_textbook_v1u12_023')
        self.assertEqual(old['source_provenance']['cross_reference'],n('طَابِعٌ'))
        self.assertEqual(get('entries.json','l1u12_008')['arabic'],n('طَابَعٌ'))
