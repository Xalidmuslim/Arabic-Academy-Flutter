import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print340LeftTail(unittest.TestCase):
    def test_slope_and_warning_not_replaced_or_extended(self):
        r=rows('entries_bayna_print340_left_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مُنْحَدِرٌ','مَنْدُوبٌ','مُنْذِرٌ'])
        self.assertEqual(next(x for x in rows('entries_nouns_environment_20261025.json') if x['id']=='ind_noun_environment_20261026_061')['arabic'],'مُنْحَدَرٌ')
        self.assertEqual(r[-1]['examples_ar'][1],n('إِنَّمَا أَنْتَ مُنْذِرٌ'))
        self.assertEqual(r[-1]['example_evidence'][1],'printed_quran_excerpt')
    def test_original_ids_and_qualified_vowels(self):
        x=next(x for x in rows('entries_level2_09_10.json') if x['id']=='l2u10_005')
        self.assertTrue(x['book_references'])
        self.assertEqual(x['source_provenance']['printed_headword'],'مَنْدِيلٌ')
        self.assertIn('مِنْدِيلٌ',' '.join(x['grammar']))
        self.assertEqual(x['examples_ar'][0],'مَسَحَ وَجْهَهُ مِنَ الْعَرَقِ بِالْمَنْدِيلِ.')
        for f,i in [('entries_level3_05_06.json','l3u06_014'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_071')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['source_provenance']['printed_page'],340)
            self.assertIn('مِنَحٌ',' '.join(e['grammar']))
