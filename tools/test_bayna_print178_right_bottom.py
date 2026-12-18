import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint178RightBottom(unittest.TestCase):
    def test_exact_headwords_and_open_masdar_discrepancy(self):
        d=Path('assets/data')
        path=d/'entries_bayna_print178_right_bottom_20261214.json'
        hungry,emb=json.loads(path.read_text())['entries']
        self.assertEqual([x['arabic'] for x in (hungry,emb)],[normalize('NFC',x) for x in ('سَغِبَ','سِفَارَةٌ')])
        self.assertEqual(hungry['source_provenance']['printed_masdar'],'سَغْبًا')
        self.assertEqual(hungry['source_provenance']['printed_masdar_status'],'visually_verified_source_discrepancy_open')
        self.assertIn(normalize('NFC','سُغُوبًا'), hungry['grammar'][1])
        self.assertIn(normalize('NFC','سَاغِبٌ'), hungry['grammar'][0])
        self.assertIn('https://ablibrary.net/book_content/b/14654/77?lang=ar', hungry['sources'])
        self.assertEqual(hungry['source_provenance']['quran_reference'],'90:14')
        self.assertEqual(hungry['examples_ar'][1],normalize('NFC','أَوْ إِطْعَامٌ فِي يَوْمٍ ذِي مَسْغَبَةٍ'))
        self.assertEqual(emb['examples_ar'][0],normalize('NFC','لِكُلِّ دَوْلَةٍ سِفَارَةٌ فِي عَوَاصِمِ الدُّوَلِ الْأُخْرَى.'))
        self.assertEqual(emb['antonyms'],[])
        self.assertEqual(emb['source_provenance']['print_continuation_column'],'left_top_same_page')
        self.assertEqual(emb['examples_ar'][1],normalize('NFC','بُنِيَتِ السِّفَارَاتُ بِالسَّعُودِيَّةِ فِي حَيٍّ بِالرِّيَاضِ؛ يُسَمَّى حَيَّ السِّفَارَاتِ.'))
        self.assertIn(path.name,(d/'corpus_manifest.json').read_text())
        self.assertTrue(all(x['book_references']==[] for x in (hungry,emb)))
