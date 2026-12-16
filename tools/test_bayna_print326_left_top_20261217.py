import json, unicodedata, unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def read(f): return json.loads((D/f).read_text())
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)
def n(s): return unicodedata.normalize("NFC",s)
class PrintedPage326LeftTop(unittest.TestCase):
    def test_saying_is_not_labelled_prophetic(self):
        for f,i in [('entries.json','l2u01_005'),('entries_nouns_health_20261025.json','ind_noun_health_20261025_074'),('entries_editorial_health_anatomy_20261027.json','editorial_health_anatomy_20261027_054')]:
            x=by_id(f,i)
            self.assertEqual(x['source_provenance']['printed_page'],326)
            self.assertEqual(x['examples_ar'][0],'شَعَرْتُ بِأَلَمٍ فِي مَعِدَتِي.')
            self.assertEqual(x['examples_ar'][1],n('الْمَعِدَةُ بَيْتُ الدَّاءِ'))
            self.assertEqual(x['example_evidence'][1],'printed_saying_not_authenticated_hadith')

    def test_printed_paste_and_mineral_have_distinct_examples(self):
        x=by_id('entries_level2_09_10.json','l2u10_011')
        self.assertEqual(x['examples_ar'][0],n('ضَعْ مَعْجُونَ الْأَسْنَانِ فِي الْفُرْشَاةِ.'))
        x=by_id('entries_advanced_ecology_20261025_b.json','editorial_earth_20261025_b_007')
        self.assertEqual(x['examples_ar'][1],n('هَذَا الرَّجُلُ مَعْدِنُهُ طَيِّبٌ.'))
        self.assertTrue(any(n('الْمَجَازِيِّ') in y for y in x['additional_meanings_ar']))
        self.assertIn('https://www.usgs.gov/science/faqs/minerals',x['sources'])
