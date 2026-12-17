import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
class Print343RightTop(unittest.TestCase):
    def test_five_restorations_and_homographic_separation(self):
        r=json.loads((D/'entries_bayna_print343_right_top_20261217.json').read_text())['entries']
        self.assertEqual([x['arabic'] for x in r],[n(x) for x in ('مَهَبٌّ','مَهَّدَ','مَهْدٌ','مُهَدَّدٌ','مِهْذَارٌ')])
        self.assertTrue(all(x['source_provenance']['pdf_page']==346 for x in r))
        self.assertEqual(r[1]['examples_ar'][2],n('وَمَهَّدْتُ لَهُ تَمْهِيدًا'))
        self.assertEqual(r[1]['example_evidence'][2],'printed_quran_full_verse')
        self.assertTrue(r[2]['examples_ar'][0].endswith('…'))
        self.assertEqual(r[2]['examples_ar'][1],n('وَيُكَلِّمُ النَّاسَ فِي الْمَهْدِ وَكَهْلًا'))
        self.assertEqual(r[2]['example_evidence'][1:3],['printed_quran_excerpt','printed_quran_excerpt'])
        self.assertEqual(r[2]['examples_ar'][2],n('الَّذِي جَعَلَ لَكُمُ الْأَرْضَ مَهْدًا'))
