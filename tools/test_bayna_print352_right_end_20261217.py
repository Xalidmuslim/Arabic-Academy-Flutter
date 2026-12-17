import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print352RightEnd(unittest.TestCase):
    def test_scattering_and_three_result_aliases(self):
        a,=rows('entries_bayna_print352_right_end_20261217.json')
        self.assertIn(n('جَمَعَ'),a['antonyms'])
        for f,k in [('entries.json','l1u15_015'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_016'),('entries_nouns_health_20261025.json','ind_noun_health_20261025_015')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(e['source_provenance']['printed_page'],352)
            self.assertIn(n('الْمُنْتَظَرَةَ مِنْهُ'),e['examples_ar'][2])
    def test_distinct_quran_boundaries(self):
        a,b=[next(x for x in rows(f) if x['id']==k) for f,k in [('entries_verbs_home_20261025.json','editorial_verbs_home_20261025_085'),('entries_bayna_textbook_v3u13_20261210.json','bayna_textbook_v3u13_065')]]
        self.assertEqual(a['example_evidence'][2],'printed_quran_excerpt')
        self.assertEqual(a['source_provenance']['quran_reference'],'12:45')
        self.assertEqual(b['example_evidence'][1],'printed_quran_full_verse')
        self.assertEqual(b['source_provenance']['quran_reference'],'40:41')
