import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print346LeftTop(unittest.TestCase):
    def test_exact_printed_heads_examples_and_root_distinctions(self):
        r=rows('entries_bayna_print346_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n(x) for x in ('مَوْكِبٌ','مَوَّلَ','مَوْلِدٌ','مُولَعٌ')])
        self.assertIn('مَوَاكِبُ',r[0]['grammar'][0])
        self.assertIn(n('مُمَوِّلٌ'),r[1]['grammar'][0])
        self.assertIn(n('مُوَلِّدٍ'),r[2]['usage_note_ar'])
        birth=r[2]
        self.assertEqual(birth['id'],'bayna_print346_left_top_20261217_1561')
        p=birth['source_provenance']
        self.assertIn(n('شَمَالِيْ الْبِلَادِ'),p['printed_first_example_ar'])
        self.assertEqual(p['second_scan_witness']['pdf_page'],350)
        self.assertNotIn('open_printed_fragment_ar',p)
        self.assertEqual(birth['examples_ar'][0],n('كَانَ مَوْلِدُهُ فِي قَرْيَةٍ صَغِيرَةٍ شَمَالِيَّ الْبِلَادِ.'))
        self.assertEqual(birth['example_evidence'],['editorial_example_i3rab_reviewed','printed_source_example'])
        self.assertIn(n('ظَرْفِ مَكَانٍ مَنْصُوبٌ'),birth['usage_note_ar'])
        self.assertIn(n('فِي شَمَالِ الْبِلَادِ'),birth['usage_note_ar'])
        self.assertEqual(r[3]['examples_ar'],[n('إِنَّهُ مُولَعٌ بِحُبِّ الْقِرَاءَةِ.')])
        self.assertTrue(all(x['source_provenance']['print_column']=='left' for x in r))
