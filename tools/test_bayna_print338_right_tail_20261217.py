import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print338RightTail(unittest.TestCase):
    def test_exact_printed_quran_and_cross_column_hadith(self):
        e=get('entries_adjectives_material_20261025.json','ind_adjective_material_20261025_012')
        self.assertEqual(e['source_provenance']['quran_reference'],'74:12')
        self.assertEqual(e['examples_ar'][1],norm('وَجَعَلْتُ لَهُ مَالًا مَمْدُودًا'))
        self.assertEqual(e['example_evidence'][1],'printed_quran_full_verse')
        m,=read('entries_bayna_print338_right_tail_20261217.json')
        self.assertEqual(m['arabic'],'مُمْسِكٌ')
        self.assertEqual(m['source_provenance']['example_continuation_column'],'left')
        self.assertTrue(m['examples_ar'][1].endswith(norm('حَتَّى يَمُوتَ أَوْ يُقْتَلَ.')))
        self.assertEqual(m['example_evidence'][1],'printed_hadith_excerpt_wording_variants')

    def test_path_and_nursing_aliases(self):
        for f,key in [('entries.json','l2u04_007'),('entries_daily_travel_20261025.json','editorial_daily_travel_20261025_024'),('entries_nouns_health_20261025.json','ind_noun_health_20261025_009'),('entries.json','l1u8_013')]:
            e=get(f,key)
            self.assertEqual(e['source_provenance']['printed_page'],338)
            self.assertEqual(e['example_evidence'][:2],['printed_source_example']*2)
