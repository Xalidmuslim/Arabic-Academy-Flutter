import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print349RightTail(unittest.TestCase):
    def test_hadith_preserves_printed_wording_not_other_version(self):
        a,b,c=rows('entries_bayna_print349_right_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c)],[n('نَازَعَ'),n('نَازِلَةٌ'),n('نَاسٌ')])
        self.assertIn(n('فَمَنْ نَازَعَنِي فِيهِمَا'),a['examples_ar'][1])
        self.assertEqual(a['example_evidence'][1],'printed_hadith_wording_alternate_muslim_wording_not_substituted')
        self.assertIn(n('نَوَازِلُ'),b['grammar'][0])
        self.assertEqual(c['source_provenance']['cross_reference'],n('إِنْسَانٌ'))
        self.assertIn(n('اِسْمُ جَمْعٍ'),c['grammar'][0])
    def test_nasaba_textbook_card_retains_examples(self):
        a=next(x for x in rows('entries_bayna_textbook_v2u06_20261210.json') if x['id']=='bayna_textbook_v2u06_061')
        self.assertEqual(a['source_provenance']['printed_page'],349)
        self.assertIn(n('نَاسَبَ الْمَوْعِدُ الطُّلَّابَ.'),a['examples_ar'])
        self.assertIn(n('خَالَفَ'),a['antonyms'][0])
