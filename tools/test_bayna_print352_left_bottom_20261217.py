import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print352LeftBottom(unittest.TestCase):
    def test_four_restored_heads_and_documented_vocalization_mismatch(self):
        a,b,c,d=rows('entries_bayna_print352_left_bottom_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c,d)],list(map(n,['نَجَدَ','نَجَرَ','نَجِسَ','نَجْلٌ'])))
        self.assertEqual(c['source_provenance']['printed_mismatched_present'],n('يَنْجُسُ'))
        self.assertEqual(c['source_provenance']['text_status'],'printed_vocalization_conflict_requires_review')
        self.assertEqual(c['source_provenance']['quran_reference'],'9:28')
    def test_stable_stars_and_excerpt(self):
        for f,k in [('entries_advanced_astronomy_20261025.json','editorial_astronomy_20261025_005'),('entries_editorial_astronomy_20261026.json','editorial_astronomy_20261026_013'),('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_034')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertIn(n('أَنْجُمٌ'),e['grammar'][0])
            self.assertEqual(e['source_provenance']['quran_reference'],'16:12')
            self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')
