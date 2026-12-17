import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print342RightTail(unittest.TestCase):
    def test_three_restorations(self):
        r=rows('entries_bayna_print342_right_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مَنْكِبٌ','مَنْكُوبٌ','مُنْهَارٌ'])
        self.assertTrue(all(x['source_provenance']['print_segment']=='tail' for x in r))
    def test_exact_quoted_forms_and_previous_textbook_id(self):
        e=next(x for x in rows('entries_bayna_textbook_v3u13_20261210.json') if x['id']=='bayna_textbook_v3u13_064')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['examples_ar'][0],n('وَتَأْتُونَ فِي نَادِيكُمُ الْمُنْكَرَ'))
        self.assertIn('مَعْرُوفٌ',' '.join(e['antonyms']))
        for file,i in [('entries.json','l2u05_014'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_001')]:
            e=next(x for x in rows(file) if x['id']==i)
            self.assertEqual(e['arabic'],'مَنْهَجٌ')
            self.assertEqual(e['examples_ar'][1],n('لِكُلٍّ جَعَلْنَا مِنْكُمْ شِرْعَةً وَمِنْهَاجًا'))
            self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')
