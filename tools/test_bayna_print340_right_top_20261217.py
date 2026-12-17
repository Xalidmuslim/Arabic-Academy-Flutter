import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
class Print340RightTop(unittest.TestCase):
    def test_alarm_course_id_and_two_distinct_senses(self):
        for f,i in [('entries.json','l1u6_026'),('entries_nouns_time_planning_20261026.json','editorial_time_20261026_031')]:
            e=next(a for a in rows(f) if a['id']==i)
            self.assertEqual(e['source_provenance']['printed_page'],340)
            self.assertEqual(e['source_provenance']['pdf_page'],343)
            self.assertTrue(any('يَقَظَتَهُ' in s for s in e['additional_meanings_ar']))
            self.assertEqual(e['examples_ar'][1],u.normalize('NFC','أَيْقَظَنِي صَوْتُ الْمُنَبِّهِ.'))
            if i=='l1u6_026':
                self.assertTrue(e['book_references'])
    def test_producer_is_not_product(self):
        r=rows('entries_bayna_print340_right_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مَنْبُوذٌ','مُنْتِجٌ'])
        self.assertTrue(any(e['id']=='editorial_daily_society_20261025_041' and e['arabic']=='مُنْتَجٌ' for e in rows('entries_daily_society_20261025.json')))
