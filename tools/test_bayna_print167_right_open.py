import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def get(name,id):
    return next(x for x in json.loads((D/name).read_text())['entries'] if x['id']==id)
def n(text):
    return normalize('NFC',text)

class BaynaPrint167RightOpenTest(unittest.TestCase):
    def test_quake_noun_plural_and_active_passive_verb(self):
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        name='entries_bayna_print167_right_open_20261214.json'
        self.assertIn('assets/data/'+name,manifest['files'])
        noun_a=get('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_075')
        noun_b=get('entries_advanced_ecology_20261025_b.json','editorial_earth_20261025_b_008')
        noun_c=get('entries_editorial_geology_climate_20261027.json','editorial_geology_climate_20261027_019')
        verb=get('entries_advanced_ecology_20261025_b.json','editorial_earth_20261025_b_014')
        plural=get('entries_bayna_textbook_v2u04_20261210.json','bayna_textbook_v2u04_026')
        water,=json.loads((D/name).read_text())['entries']
        self.assertEqual([plural['arabic'],water['arabic']],['زَلَازِلُ','زُلَالٌ'])
        self.assertEqual(plural['source_provenance']['cross_reference'],'زِلْزَالٌ')
        self.assertIn(n('الزُّلَالِ'),water['examples_ar'][0])
        for row in [noun_a,noun_b,noun_c,verb,plural,water]:
            p=row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(167,171,'right'))
        for row in (noun_a,noun_b,noun_c):
            self.assertEqual(row['source_provenance']['quran_reference'],'99:1; 33:11')
            self.assertEqual(row['examples_ar'][2],n('هُنَالِكَ ابْتُلِيَ الْمُؤْمِنُونَ وَزُلْزِلُوا زِلْزَالًا شَدِيدًا'))
            self.assertIn(n('«زَلْزَالٌ» بِالْفَتْحِ'),row['usage_note_ar'])
        self.assertEqual(verb['examples_ar'][0],n('إِذَا زُلْزِلَتِ الْأَرْضُ زِلْزَالَهَا'))
        self.assertIn(n('«زَلْزَلَ» الْمُتَعَدِّي'),verb['usage_note_ar'])
