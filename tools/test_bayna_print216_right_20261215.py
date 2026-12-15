"""Printed page 216 right column distinguishes bait, taste, action and instance."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

class Print216RightTest(unittest.TestCase):
    def test_scoped_restored_ids_and_print_variant(self):
        chunk='entries_bayna_print216_right_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(216,220,'right'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print216_20261215_{i}',n(h)) for i,h in enumerate(['طُعْمٌ','طَعَنَ','طَعْنَةٌ'],256)])
        self.assertEqual(rows[1]['source_provenance']['printed_imperfect'],n('يَطْعُنُ'))
        self.assertIn(n('يَطْعَنُ'),rows[1]['grammar'][0])
        self.assertEqual(rows[1]['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
        separate=[('entries_bayna_textbook_v3u14_20261207.json','bayna_textbook_v3u14_051','طَعْمٌ'),
                  ('entries_level4_draft_11_12.json','l4u12_017','طَعْنٌ')]
        for file,key,word in separate:
            row,=[r for r in json.loads((D/file).read_text())['entries'] if r['id']==key]
            self.assertEqual(row['arabic'],n(word))
