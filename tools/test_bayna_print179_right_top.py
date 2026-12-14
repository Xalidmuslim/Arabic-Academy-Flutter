import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint179RightTop(unittest.TestCase):
    def test_existing_ship_and_two_distinct_quran_excerpts(self):
        d=Path('assets/data')
        f,=json.loads((d/'entries_bayna_print179_right_top_20261214.json').read_text())['entries']
        ships=json.loads((d/'entries_nouns_transport_20261025.json').read_text())['entries']
        s=next(e for e in ships if e['id']=='ind_noun_transport_20261026_090')
        self.assertEqual(s['book_references'][0]['printed_glossary_position'],33)
        self.assertEqual(s['source_provenance']['quran_reference'],'18:79')
        self.assertTrue(s['examples_ar'][1].endswith('يَعْمَلُونَ فِي الْبَحْرِ'))
        self.assertEqual(f['source_provenance']['quran_references'],['2:142','4:5'])
        self.assertEqual(f['examples_ar'][1],normalize('NFC','وَلَا تُؤْتُوا السُّفَهَاءَ أَمْوَالَكُمْ'))
