import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print339RightTop(unittest.TestCase):
    def test_exact_printed_quran_excerpt_and_sources_plural(self):
        grant,sources=read('entries_bayna_print339_right_top_20261217.json')
        self.assertEqual(grant['arabic'],norm('مَنَّ'))
        self.assertEqual(grant['source_provenance']['quran_reference'],'28:5')
        self.assertEqual(grant['examples_ar'][1],norm('وَنُرِيدُ أَنْ نَمُنَّ عَلَى الَّذِينَ اسْتُضْعِفُوا فِي الْأَرْضِ'))
        self.assertEqual(grant['example_evidence'][1],'printed_quran_excerpt')
        self.assertEqual(sources['source_provenance']['cross_reference'],'مَنْبَعٌ')

    def test_from_not_merged_with_who_and_climate_keeps_all_ids(self):
        a=get('entries.json','l1u4_032');b=get('entries.json','l1u4_027')
        self.assertEqual((a['arabic'],b['arabic']),('مِنْ','مَنْ'))
        self.assertEqual(a['source_provenance']['printed_page'],339)
        for f,key in [('entries_level4_draft_03_04.json','l4draft04_023'),('entries_level2_15_16.json','l2u15_010'),('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_003')]:
            e=get(f,key)
            self.assertEqual(e['source_provenance']['pdf_page'],342)
            self.assertEqual(e['examples_ar'][0],'مِصْرُ مُنَاخُهَا مُعْتَدِلٌ.')
