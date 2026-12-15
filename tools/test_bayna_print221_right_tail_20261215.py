"""Printed p. 221 right lower: noun, verb, two textbook IDs and departure."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f): return json.loads((D/f).read_text())
class Print221RightTailTest(unittest.TestCase):
    def test_exact_printed_heads_and_cross_references(self):
        chunk='entries_bayna_print221_right_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(221,225,'right'))
        rows=obj['entries']
        self.assertEqual([x['arabic'] for x in rows],list(map(n,['ظَرْفٌ','ظَرُفَ','ظَعَنَ'])))
        self.assertEqual([x['id'] for x in rows],[f'bayna_print221_20261215_{x}' for x in range(304,307)])
        self.assertIn(n('يَظْرُفُ'),rows[1]['grammar'][0])
        self.assertIn(n('يَظْعَنُ'),rows[2]['grammar'][0])
        for file,key,ref,index in [
            ('entries_bayna_textbook_v3u15_20261208.json','bayna_textbook_v3u15_022','ظَرْفٌ',51),
            ('entries_bayna_textbook_v4u12_20261212.json','bayna_textbook_v4u12_041','ظَرُفَ',66),
        ]:
            row=next(x for x in data(file)['entries'] if x['id']==key)
            self.assertEqual(row['source_provenance']['cross_reference'],n(ref))
            self.assertEqual(row['book_references'][0]['index'],index)
