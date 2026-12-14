import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint172LeftMiddleTest(unittest.TestCase):
    def test_defective_participle_verse_and_contrast(self):
        a=get('entries_bayna_textbook_v2u06_20261210.json','bayna_textbook_v2u06_034')
        self.assertIn(a['book_reference'],a['book_references'])
        self.assertEqual(a['source_provenance']['quran_reference'],'68:43 (excerpt)')
        self.assertEqual(a['examples_ar'][1],normalize('NFC','وَقَدْ كَانُوا يُدْعَوْنَ إِلَى السُّجُودِ وَهُمْ سَالِمُونَ'))
        f='entries_bayna_print172_left_middle_20261214.json'
        a=get(f,'bayna_print172_20261214_010')
        self.assertEqual(a['arabic'],'سَامٍ')
        self.assertIn(normalize('NFC','سَامٍّ'),a['usage_note_ar'])
        b=get(f,'bayna_print172_20261214_011')
        self.assertTrue(any(x.startswith('مُنْخَفِضٌ') for x in b['antonyms']))
