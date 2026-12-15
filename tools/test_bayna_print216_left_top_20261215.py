"""Printed page 216 left upper column preserves form and vowel variants."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

class Print216LeftTopTest(unittest.TestCase):
    def test_scoped_restored_ids_and_print_variant(self):
        chunk='entries_bayna_print216_left_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(216,220,'left'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print216_20261215_{i}',n(h)) for i,h in enumerate(['طُغَاةٌ','طَغَى','طَفَا','طَفَحَ','طَفْرَةٌ'],259)])
        self.assertEqual(rows[0]['source_provenance']['cross_reference'],n('طَاغِيَةٌ'))
        self.assertEqual(rows[1]['source_provenance']['quran_reference'],'20:24; 79:17')
        self.assertIn(n('يَطْغُو'),rows[1]['grammar'][0])
        self.assertIn(n('يَطْفُو'),rows[2]['grammar'][0])
        self.assertIn(n('رَسَبَ'),rows[2]['antonyms'][0])
        self.assertIn(n('يَطْفَحُ'),rows[3]['grammar'][0])
        self.assertEqual(rows[-1]['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
