import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def n(s): return normalize('NFC',s)
class BaynaPrint169RightMiddleTest(unittest.TestCase):
    def test_new_words_and_uniform_stable_reference(self):
        name='entries_bayna_print169_right_middle_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        a,b=json.loads((D/name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b)],list(map(n,['زَوَّرَ','زَوْرَقٌ'])))
        self.assertEqual(a['source_provenance']['printed_verbal_noun'],n('تَزْوِيرٌ'))
        self.assertEqual(b['source_provenance']['printed_plural'],n('زَوَارِقُ'))
        self.assertEqual(b['examples_ar'][0],n('تَجَوَّلْنَا فِي الْبُحَيْرَةِ عَلَى زَوْرَقٍ لِأَخِي.'))
        c=next(x for x in json.loads((D/'entries_practical_textiles_20261025.json').read_text())['entries'] if x['id']=='editorial_textiles_20261025_039')
        self.assertTrue(c['book_references'])
        self.assertEqual(c['source_provenance']['printed_plural'],n('أَزْيَاءٌ'))
        for row in (a,b,c):
            v=row['source_provenance'];self.assertEqual((v['printed_page'],v['pdf_page'],v['print_column']),(169,173,'right'))
