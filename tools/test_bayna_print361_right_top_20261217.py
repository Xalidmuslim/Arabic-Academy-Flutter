import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'

def n(s):
    return u.normalize('NFC', s)

def rows(f):
    return json.loads((D / f).read_text())['entries']

def one(f, k):
    return next(x for x in rows(f) if x['id'] == k)

class Print361RightTop(unittest.TestCase):
    def test_exact_print_and_hadith_variants(self):
        a, = rows('entries_bayna_print361_right_top_20261217.json')
        self.assertEqual(a['arabic'],n('نَقَشَ'))
        self.assertIn(n('نُقِشَ'),a['examples_ar'][0])
        self.assertEqual(a['example_evidence'][0],'printed_source_example_with_hadith_inscription')
        b=one('entries.json','l2u01_043')
        self.assertEqual(b['example_evidence'][1],'printed_hadith_excerpt_matching_al_bazzar_variant')
        self.assertEqual(b['examples_ar'][1],n('مَا نَقَصَ مَالٌ مِنْ صَدَقَةٍ'))
        self.assertIn(n('مَا نَقَصَتْ صَدَقَةٌ مِنْ مَالٍ'),b['usage_note_ar'])

    def test_existing_noun_cross_reference_scoped(self):
        for f,i in [('entries_level4_draft_05_06.json','l4draft05_027'),('entries_nouns_commerce_20261025.json','ind_noun_commerce_20261026_091')]:
            b = one(f,i)
            self.assertEqual((b['source_provenance']['printed_page'],b['source_provenance']['pdf_page']),(361,364))
            self.assertEqual(b['source_provenance']['cross_reference'],n('نَقَصَ'))
            self.assertNotIn('printed_source_example',b['example_evidence'])
