"""Printed p. 219 right tail: stable IDs, four distinct entries and continuation."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print219RightTailTest(unittest.TestCase):
    def test_scoped_restored_ids_and_preserved_variants(self):
        chunk='entries_bayna_print219_right_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(219,223,'right'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[('bayna_print219_20261215_294',n('طَوَّقَ'))])
        for file,key,h in [
            ('entries_bayna_textbook_v2u03_20261210.json','bayna_textbook_v2u03_040','طُولٌ'),
            ('entries_practical_textiles_20261025.json','editorial_textiles_20261025_053','طَوَى'),
            ('entries.json','demo24','طَوِيلٌ'),
        ]:
            row=get(file,key)
            self.assertEqual(row['arabic'],n(h))
            self.assertEqual(row['source_provenance']['print_segment'],'right_tail')
            self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
            if h=='طَوِيلٌ':
                self.assertEqual(row['source_provenance']['example_continuation_column'],'left')
            if h=='طَوَى':
                self.assertIn(n('يَطْوِي'),row['grammar'][0])
