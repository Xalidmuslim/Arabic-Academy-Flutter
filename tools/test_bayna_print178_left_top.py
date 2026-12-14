import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint178LeftTop(unittest.TestCase):
    def test_homographs_and_excerpt_stay_distinct(self):
        p=Path('assets/data/entries_bayna_print178_left_top_20261214.json')
        e=json.loads(p.read_text())['entries']
        self.assertEqual([x['arabic'] for x in e],[normalize('NFC',x) for x in ('سَفَاسِفُ','سَفَحَ','سَفْحٌ')])
        self.assertEqual([x['id'][-3:] for x in e],['013','014','015'])
        self.assertEqual(e[1]['source_provenance']['quran_reference'],'6:145')
        self.assertEqual(e[1]['examples_ar'][1],normalize('NFC','أَوْ دَمًا مَسْفُوحًا'))
        self.assertNotIn('quran_reference',e[2]['source_provenance'])
        self.assertTrue(all(x['source_provenance']['print_column']=='left' for x in e))
