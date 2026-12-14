import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint171RightCloseTest(unittest.TestCase):
    def test_existing_coast_ids_and_verse_boundaries(self):
        for f,i in [('entries.json','l1u10_036'),('entries_level2_13_14.json','l2u13_010'),('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_045')]:
            e=get(f,i)
            self.assertEqual(e['source_provenance']['printed_page'],171)
            self.assertEqual(e['source_provenance']['printed_example_continuation_column'],'left')
            self.assertEqual(e['source_provenance']['quran_reference'],'20:39 (excerpt)')
            self.assertEqual(e['examples_ar'][1],normalize('NFC','فَاقْذِفِيهِ فِي الْيَمِّ فَلْيُلْقِهِ الْيَمُّ بِالسَّاحِلِ'))
    def test_new_heads_and_literal_versus_figurative(self):
        f='entries_bayna_print171_right_close_20261214.json'
        a=get(f,'bayna_print171_20261214_005')
        self.assertEqual(a['source_provenance']['printed_present'],'يَسِيحُ')
        b=get(f,'bayna_print171_20261214_006')
        self.assertIn('سُوحٌ',b['grammar'][0])
        c=get(f,'bayna_print171_20261214_007')
        self.assertEqual(c['source_provenance']['quran_reference'],'10:79')
        self.assertIn(normalize('NFC','اسْتِعْمَالٌ مَجَازِيٌّ'),c['additional_meanings_ar'][0])
