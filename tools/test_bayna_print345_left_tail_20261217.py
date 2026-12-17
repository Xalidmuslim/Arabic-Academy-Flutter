import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print345LeftTail(unittest.TestCase):
    def test_razor_gender_and_genre_are_kept_distinct(self):
        a,b=rows('entries_bayna_print345_left_tail_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),(n('مُوسَى'),n('مُوَشَّحَاتٌ')))
        self.assertIn('مَوَاسٍ',a['grammar'][0])
        self.assertIn('خِلَافٌ',a['grammar'][0])
        self.assertIn(n('الْأَدْوَارِ وَالْأَقْفَالِ'),b['meaning_ar'])
        self.assertEqual(b['examples_ar'],[n('أَسْتَمْتِعُ بِقِرَاءَةِ الْمُوَشَّحَاتِ الْأَنْدَلُسِيَّةِ.')])

    def test_encyclopedia_existing_ids_keep_printed_title(self):
        for f,i in [('entries_level3_05_06.json','l3u05_016'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_024')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['source_provenance']['printed_page'],345)
            self.assertEqual(e['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
            self.assertIn(n('الْمَوْسُوعَةِ الْعَرَبِيَّةِ الْعَالَمِيَّةِ'),e['examples_ar'][0])
