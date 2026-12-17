import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print350LeftTop(unittest.TestCase):
    def test_deficiency_and_invalidating_are_distinct(self):
        a,b=[next(x for x in rows(f) if x['id']==k) for f,k in [('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_078'),('entries_bayna_textbook_v3u07_20261210.json','bayna_textbook_v3u07_038')]]
        self.assertEqual([x['source_provenance']['print_column'] for x in (a,b)],['left','left'])
        self.assertIn(n('تَامٌّ'),a['antonyms'])
        self.assertIn(n('نَوَاقِضُ'),b['grammar'][0])
    def test_three_restored_heads(self):
        a,b,c=rows('entries_bayna_print350_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c)],list(map(n,['نَاقَضَ','نَاقِلَةٌ','نَاقُوسٌ'])))
        self.assertIn(n('يُنَاقِضُ أَقْوَالَهُ'),a['examples_ar'][0])
        self.assertIn(n('مِنَ الدُّوَلِ الْمُنْتِجَةِ إِلَى الدُّوَلِ الْمُسْتَهْلِكَةِ'),b['examples_ar'][0])
        self.assertIn(n('نَوَاقِيسُ'),c['grammar'][0])
