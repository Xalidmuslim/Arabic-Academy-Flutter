import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def n(s): return normalize('NFC',s)
class BaynaPrint169RightTailTest(unittest.TestCase):
    def test_increase_and_visit_cross_column_without_duplicate(self):
        name='entries_bayna_print169_right_tail_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        a,=json.loads((D/name).read_text())['entries']
        self.assertEqual(a['arabic'],n('زِيَادَةٌ'))
        self.assertEqual(len(a['additional_meanings_ar']),1)
        self.assertIn(n('عَجْزٌ'),a['antonyms'][1])
        for f,i in [('entries_level3_15_16.json','l3u16_024'),('entries_daily_society_20261025.json','editorial_daily_society_20261025_011')]:
            b=next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==i)
            self.assertTrue(b['source_provenance']['printed_examples_continue_in_left_column'])
            self.assertEqual(b['examples_ar'][1],n('زِيَارَةُ الْمَرْضَى فِي الْمُسْتَشْفَى تُخَفِّفُ عَنْهُمْ.'))
            self.assertTrue(b['examples_ar'][2].endswith(n('أَمَلُ كُلِّ مُسْلِمٍ.')))
            if i=='l3u16_024': self.assertEqual(len(b['book_references']),2)
