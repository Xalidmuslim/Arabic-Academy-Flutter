import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint178LeftMiddle(unittest.TestCase):
    def test_travel_and_book_are_not_merged(self):
        d=Path('assets/data')
        src=json.loads((d/'entries_bayna_textbook_v1u12_20261209.json').read_text())['entries']
        trip=next(x for x in src if x['id']=='bayna_textbook_v1u12_018')
        bk,=json.loads((d/'entries_bayna_print178_left_middle_20261214.json').read_text())['entries']
        self.assertEqual((trip['arabic'],bk['arabic']),('سَفَرٌ','سِفْرٌ'))
        self.assertEqual(trip['book_references'][0]['printed_glossary_position'],18)
        self.assertEqual(trip['examples_ar'][0],normalize('NFC','فَمَنْ كَانَ مِنْكُمْ مَرِيضًا أَوْ عَلَى سَفَرٍ فَعِدَّةٌ مِنْ أَيَّامٍ أُخَرَ'))
        self.assertEqual(trip['source_provenance']['quran_reference'],'2:184')
        self.assertEqual(bk['source_provenance']['quran_reference'],'62:5')
        self.assertTrue(bk['examples_ar'][1].endswith('يَحْمِلُ أَسْفَارًا'))
