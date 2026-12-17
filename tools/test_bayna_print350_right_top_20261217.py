import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print350RightTop(unittest.TestCase):
    def test_new_verbs_and_partial_quran_example(self):
        a,b,c=rows('entries_bayna_print350_right_top_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c)],[n('نَاغَمَ'),n('نَافَحَ'),n('نَافَسَ')])
        self.assertIn(n('فَهَدَأَ'),a['examples_ar'][0])
        self.assertIn(n('عَنِ الْإِسْلَامِ'),b['examples_ar'][0])
        self.assertEqual(c['source_provenance']['quran_reference'],'83:26')
        self.assertEqual(c['examples_ar'][1],n('وَفِي ذَلِكَ فَلْيَتَنَافَسِ الْمُتَنَافِسُونَ'))
        self.assertEqual(c['example_evidence'][1],'printed_quran_excerpt')
    def test_existing_window_distinguishes_the_adjective(self):
        a=next(x for x in rows('entries_daily_travel_20261025.json') if x['id']=='editorial_daily_travel_20261025_025')
        self.assertEqual(a['source_provenance']['printed_page'],350)
        self.assertIn(n('طَعْنَةٍ نَافِذَةٍ'),a['examples_ar'][2])
        self.assertIn(n('نَظَرَ مِنْ نَافِذَةِ الْقِطَارِ.'),a['examples_ar'])
