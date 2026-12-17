import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print344Tail(unittest.TestCase):
    def test_exact_printed_plurals_and_citizen_distinction(self):
        r=rows('entries_bayna_print344_left_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مَوَاضِعُ','مَوَاطِنُ','مَوَاعِظُ'])
        self.assertEqual([x['source_provenance']['cross_reference'] for x in r],['مَوْضِعٌ','مَوْطِنٌ','مَوْعِظَةٌ'])
        self.assertIn('مُوَاطِنٍ',r[1]['usage_note_ar'])
        for f,i in [('entries_level3_03_04.json','l3u03_008'),('entries_nouns_community_20261025.json','ind_noun_community_20261026_002')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['arabic'],'مُوَاطِنٌ')
            self.assertIn('مَوَاطِنُ',e['usage_note_ar'])
            self.assertEqual(e['source_provenance']['printed_page'],344)

    def test_appointments_do_not_hide_the_print_discrepancy(self):
        r=next(x for x in rows('entries_bayna_textbook_v3u11_20261210.json') if x['id']=='bayna_textbook_v3u11_049')
        self.assertTrue(r['book_references'])
        self.assertEqual(r['source_provenance']['cross_reference'],'مَوْعِدٌ')
        self.assertEqual(r['source_provenance']['text_status'],'printed_cross_reference_verified_differs_from_academic_plural')
        self.assertIn('مِيعَادٍ',r['grammar'][0])
        self.assertIn('مَوَاعِدُ',r['grammar'][0])
        self.assertIn(n('حَدَّدْنَا مَوَاعِيدَ الدُّرُوسِ.'),r['examples_ar'])
