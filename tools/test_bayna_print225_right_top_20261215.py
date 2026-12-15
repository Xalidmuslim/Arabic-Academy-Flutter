"""Printed p. 225: six right-column headwords and exact quotation witnesses."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):return json.loads((D/f).read_text())
def row(f,k):return next(r for r in data(f)['entries'] if r['id']==k)
class Print225TopTest(unittest.TestCase):
    def test_exact_printed_heads_passages_and_separate_homographs(self):
        chunk='entries_bayna_print225_right_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(225,230,'right'))
        want=['عَافَ','عَافَى','عَاقَ']
        self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,want)))
        self.assertEqual([x['id'] for x in obj['entries']],[f'bayna_print225_20261215_{j}' for j in range(328,331)])
        self.assertIn(n('يَعَافُ'),obj['entries'][0]['grammar'][0])
        self.assertIn(n('يُعَافِي'),obj['entries'][1]['grammar'][0])
        self.assertIn(n('يَعُوقُ'),obj['entries'][2]['grammar'][0])
        punish=row('entries_level2_13_14.json','l2u14_035')
        self.assertEqual(punish['source_provenance']['quran_reference'],'16:126')
        self.assertEqual(punish['examples_ar'][1],n('وَإِنْ عَاقَبْتُمْ فَعَاقِبُوا بِمِثْلِ مَا عُوقِبْتُمْ بِهِ وَلَئِنْ صَبَرْتُمْ لَهُوَ خَيْرٌ لِلصَّابِرِينَ'))
        consequence=row('entries_level3_11_12.json','l3u11_023')
        self.assertEqual(consequence['source_provenance']['quran_reference'],['3:137','16:36'])
        self.assertEqual(consequence['examples_ar'][1],n('فَسِيرُوا فِي الْأَرْضِ فَانْظُرُوا كَيْفَ كَانَ عَاقِبَةُ الْمُكَذِّبِينَ'))
        self.assertEqual(row('entries_bayna_textbook_v3u15_20261208.json','bayna_textbook_v3u15_024')['examples_ar'][0],n('عَاطِفَةُ الْأُمُومَةِ مِنْ أَقْوَى الْعَوَاطِفِ.'))
