import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print342LeftMid(unittest.TestCase):
    def test_strong_and_windward_plural(self):
        r=rows('entries_bayna_print342_left_mid_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n('مَنِيعٌ'),n('مَهَابُّ')])
        self.assertEqual(r[1]['source_provenance']['cross_reference'],n('مَهَبٌّ'))
        self.assertEqual(r[1]['example_evidence'],['editorial_example_i3rab_reviewed'])
    def test_migrant_two_quoted_fragments_not_mixed(self):
        e=next(x for x in rows('entries_level3_03_04.json') if x['id']=='l3u03_004')
        self.assertEqual(e['source_provenance']['quran_reference'],'9:100')
        self.assertEqual(e['source_provenance']['secondary_quran_reference'],'29:26')
        self.assertEqual(e['examples_ar'][1],n('وَالسَّابِقُونَ الْأَوَّلُونَ مِنَ الْمُهَاجِرِينَ وَالْأَنْصَارِ'))
        self.assertEqual(e['examples_ar'][2],n('وَقَالَ إِنِّي مُهَاجِرٌ إِلَى رَبِّي'))
        self.assertIn(n('يَتَعَلَّمُ الْمُهَاجِرُ لُغَةَ الْبَلَدِ الْجَدِيدِ.'),e['examples_ar'])
