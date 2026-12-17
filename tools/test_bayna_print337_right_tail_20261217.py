import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print337RightTail(unittest.TestCase):
    def test_contaminated_versus_contaminant_and_exact_examples(self):
        e=get('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_129')
        self.assertEqual(norm(e['arabic']),norm('مُلَوَّثٌ'))
        self.assertEqual(norm(get('entries_level2_15_16.json','l2u15_027')['arabic']),norm('مُلَوِّثٌ'))
        self.assertEqual(e['source_provenance']['printed_page'],337)
        self.assertTrue(e['examples_ar'][0].endswith(norm('وَثَوْبُهُ مُلَوَّثٌ بِالْحِبْرِ.')))

    def test_salinity_ids_and_plant(self):
        for f,key in [('entries_daily_food_20261025.json','editorial_daily_food_20261025_051'),('entries_level3_13_14.json','l3u14_020')]:
            e=get(f,key)
            self.assertEqual(e['source_provenance']['pdf_page'],340)
            self.assertEqual(e['examples_ar'][0],norm('مَاءُ الْبَحْرِ أَشَدُّ مُلُوحَةً مِنْ مِيَاهِ النَّهْرِ.'))
        plant,=read('entries_bayna_print337_right_tail_20261217.json')
        self.assertEqual(plant['arabic'],norm('مُلُوخِيَّةٌ'))
        self.assertEqual(plant['example_evidence'],['printed_source_example'])
