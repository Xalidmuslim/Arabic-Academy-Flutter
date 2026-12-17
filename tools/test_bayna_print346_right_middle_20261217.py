import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
def get(f,i): return next(x for x in rows(f) if x['id']==i)

class Print346RightMiddle(unittest.TestCase):
    def test_appointment_print_discrepancy_and_excerpt(self):
        e=get('entries.json','l1u15_006')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['source_provenance']['print_plural'],'مَوَاعِيدُ')
        self.assertIn('مَوَاعِدُ',e['grammar'][0])
        self.assertIn(n('إِنَّ مَوْعِدَهُمُ الصُّبْحُ أَلَيْسَ الصُّبْحُ بِقَرِيبٍ'),e['examples_ar'])
        self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')

    def test_admonition_and_reverence_records(self):
        a,b=rows('entries_bayna_print346_right_middle_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b)],[n('مَوْعِظَةٌ'),n('مُوَقَّرٌ')])
        self.assertEqual(a['examples_ar'][1],n('هَذَا بَيَانٌ لِلنَّاسِ وَهُدًى وَمَوْعِظَةٌ لِلْمُتَّقِينَ'))
        self.assertEqual(a['example_evidence'][1],'printed_quran_full_verse')
        self.assertIn(n('أُسْتَاذُنَا عَالِمٌ مُوَقَّرٌ مِنْ طُلَّابِهِ.'),b['examples_ar'])
