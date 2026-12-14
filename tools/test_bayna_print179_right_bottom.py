import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint179RightBottom(unittest.TestCase):
    def test_associated_form_and_cross_column_water_example(self):
        d=Path('assets/data')
        illness,=json.loads((d/'entries_bayna_print179_right_bottom_20261214.json').read_text())['entries']
        self.assertEqual(illness['source_provenance']['quran_reference'],'37:89')
        self.assertEqual(illness['examples_ar'][1],normalize('NFC','فَقَالَ إِنِّي سَقِيمٌ'))
        self.assertEqual(illness['example_evidence'][1],'printed_quran_full_verse_associated_form')
        w=next(x for x in json.loads((d/'entries_level3_09_10.json').read_text())['entries'] if x['id']=='l3u10_027')
        self.assertEqual(w['source_provenance']['print_continuation_column'],'left_top_same_page')
        self.assertEqual(w['book_references'][1]['printed_glossary_position'],35)
        self.assertEqual(w['examples_ar'][2],normalize('NFC','فَسَقَى لَهُمَا ثُمَّ تَوَلَّى إِلَى الظِّلِّ'))
        for p,i in [('entries_level3_13_14.json','l3u14_032'),('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_064')]:
            self.assertTrue(any(x['id']==i for x in json.loads((d/p).read_text())['entries']))
