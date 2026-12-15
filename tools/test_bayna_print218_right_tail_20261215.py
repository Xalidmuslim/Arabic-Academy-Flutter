"""Printed p. 218 right tail distinguishes hope, aspiration and sound."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print218RightTailTest(unittest.TestCase):
    def test_scoped_restored_ids_and_preserved_variants(self):
        chunk='entries_bayna_print218_right_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(218,222,'right'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print218_20261215_{i}',n(h)) for i,h in enumerate(['طَمِعَ','طَنَّ','طُنُبٌ'],277)])
        self.assertTrue(rows[0]['examples_ar'][1].endswith(n('أَنْ يُدْخَلَ جَنَّةَ نَعِيمٍ﴾')))
        self.assertEqual(rows[0]['source_provenance']['quran_reference'],'70:38')
        self.assertIn(n('يَطِنُّ'),rows[1]['grammar'][0])
        self.assertEqual(rows[2]['source_provenance']['editorial_alternative_vowel'],n('طُنْبٌ'))
        self.assertEqual(rows[2]['source_provenance']['print_vowel_scope'],
                         'initial_damma_visible_inner_vowel_unmarked_editorial_primary_from_grammar_sources')
        source=get('entries_level2_11_12.json','l2u12_005')
        self.assertEqual(source['source_provenance']['cross_reference'],n('طَمَحَ'))
        self.assertEqual(source['arabic'],n('طُمُوحٌ'))
        self.assertEqual(get('entries_bayna_textbook_v3u15_20261208.json',
                             'bayna_textbook_v3u15_021')['arabic'],n('طَمُوحٌ'))
