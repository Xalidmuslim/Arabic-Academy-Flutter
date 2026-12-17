import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print356LeftMiddle(unittest.TestCase):
    def test_rescue_and_pickpocket_senses_and_anthem(self):
        a,b=rows('entries_bayna_print356_left_mid_20261217.json')
        self.assertEqual([a['arabic'],b['arabic']],list(map(n,['نَشَلَ','نَشِيدٌ'])))
        self.assertIn(n('يَنْشُلُ'),a['grammar'][0])
        self.assertIn(n('يَنْشِلُ'),a['grammar'][0])
        self.assertIn(n('السَّبَّاحُ الْوَلَدَ مِنَ الْمَاءِ'),a['examples_ar'][1])
        self.assertIn(n('النَّشِيدَ الْوَطَنِيَّ'),b['examples_ar'][0])
    def test_starch_examples_are_print_examples_not_advice(self):
        e=next(x for x in rows('entries_daily_food_20261025.json') if x['id']=='editorial_daily_food_20261025_069')
        self.assertEqual(e['example_evidence'][:2],['printed_source_example_not_dietary_advice']*2)
        self.assertIn(n('لَا لِتَقْدِيمِ نَصِيحَةٍ غِذَائِيَّةٍ'),e['usage_note_ar'])
        self.assertTrue(e['book_references'])
