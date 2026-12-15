"""Printed p. 219 right top preserves Quran witnesses and source IDs."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print219RightTopTest(unittest.TestCase):
    def test_scoped_restored_ids_and_preserved_variants(self):
        chunk='entries_bayna_print219_right_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(219,223,'right'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print219_20261215_{i}',n(h)) for i,h in enumerate(['طَوْدٌ','طَوْرٌ','طَوْقٌ'],291)])
        self.assertEqual(rows[0]['source_provenance']['quran_reference'],'26:63')
        self.assertEqual(rows[0]['examples_ar'][1],n('﴿فَكَانَ كُلُّ فِرْقٍ كَالطَّوْدِ الْعَظِيمِ﴾'))
        self.assertEqual(rows[1]['source_provenance']['quran_reference'],'71:14')
        self.assertEqual(rows[1]['examples_ar'][1],n('﴿وَقَدْ خَلَقَكُمْ أَطْوَارًا﴾'))
        self.assertEqual(get('entries_level3_05_06.json','l3u06_031')['source_provenance']['printed_page'],219)
        self.assertEqual(get('entries_verbs_learning_20261025.json',
                             'editorial_verbs_learning_20261025_087')['arabic'],n('طَوَّرَ'))
