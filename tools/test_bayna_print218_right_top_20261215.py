"""Printed p. 218 upper right, excluding captions as separate headwords."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print218RightTopTest(unittest.TestCase):
    def test_scoped_restored_ids_and_published_witnesses(self):
        chunk='entries_bayna_print218_right_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(218,222,'right'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print218_20261215_{i}',n(h)) for i,h in enumerate(['طَمَحَ','طَمَرَ','طَمَسَ'],274)])
        self.assertIn(n('يَطْمِرُ'),rows[1]['grammar'][0])
        self.assertIn(n('يَطْمِسُ'),rows[2]['grammar'][0])
        self.assertIn(n('يَطْمُسُ'),rows[2]['grammar'][0])
        self.assertEqual(rows[2]['source_provenance']['quran_reference'],'4:47')
        self.assertEqual(rows[2]['examples_ar'][1],n('﴿مِنْ قَبْلِ أَنْ نَطْمِسَ وُجُوهًا فَنَرُدَّهَا عَلَى أَدْبَارِهَا﴾'))
        tomato=get('entries.json','l1u9_026')
        greedy=get('entries_adjectives_character_20261025.json','ind_adjective_character_20261025_072')
        self.assertEqual([x['arabic'] for x in (tomato,greedy)],list(map(n,['طَمَاطِمُ','طَمَّاعٌ'])))
        self.assertIn(n('قَنُوعٌ'),greedy['antonyms'][0])
        self.assertIn(n('طَمَاطِمَةٌ'),tomato['grammar'][0])
