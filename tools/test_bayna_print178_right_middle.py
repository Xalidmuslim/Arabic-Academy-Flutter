import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint178RightMiddle(unittest.TestCase):
    def test_existing_ids_vocalizations_and_exact_verse(self):
        def read(name):
            return json.loads((Path('assets/data')/name).read_text())['entries']
        happy,=read('entries_bayna_print178_right_middle_20261214.json')
        self.assertEqual(happy['source_provenance']['cross_reference'], 'سَعِيدٌ')
        width=next(x for x in read('entries_level4_draft_15_16.json') if x['id']=='l4u15_025')
        self.assertEqual(width['source_provenance']['printed_alternate'], 'سِعَةٌ')
        self.assertEqual(width['source_provenance']['quran_reference'], '65:7')
        self.assertEqual(width['examples_ar'][1],normalize('NFC','لِيُنْفِقْ ذُو سَعَةٍ مِنْ سَعَتِهِ'))
        self.assertEqual(width['book_references'][0]['index'],25)
        self.assertTrue(any(x['id']=='editorial_computing_20261025_b_024' for x in read('entries_advanced_computing_20261025_b.json')))
        price=next(x for x in read('entries_daily_society_20261025.json') if x['id']=='editorial_daily_society_20261025_042')
        self.assertEqual(price['examples_ar'][0],normalize('NFC','مَا سِعْرُ الذَّهَبِ فِي هَذَا الْبَلَدِ؟'))
        self.assertEqual(price['book_references'][0]['printed_glossary_position'],10)
        self.assertTrue(any(x['id']=='ind_noun_commerce_20261026_034' for x in read('entries_nouns_commerce_20261025.json')))
