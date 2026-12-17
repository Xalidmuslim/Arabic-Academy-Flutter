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

class Print360LeftEnd(unittest.TestCase):
    def test_exact_print_and_subentry_identity(self):
        a,b,c,d,e = rows('entries_bayna_print360_left_end_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c,d,e)], list(map(n, ['نَقَّبَ','نَقَدَ','نَقَّرَ','نَقَرَ','نِقْرِسٌ'])))
        self.assertEqual(a['example_evidence'][1],'printed_quran_excerpt')
        self.assertEqual(a['source_provenance']['quran_reference'],'50:36')
        self.assertIn(n('التَّاجِرَ الْمَالَ'), b['examples_ar'][0])
        self.assertNotEqual(c['id'],d['id'])
        self.assertEqual(d['source_provenance']['printed_headword'],n('نَقَّرَ'))
        self.assertEqual(d['source_provenance']['printed_subentry'],n('نَقَرَ'))
        self.assertEqual(e['source_provenance']['example_printed_page'],361)
        self.assertEqual(e['example_evidence'][0],'printed_source_example_linguistic_not_medical_guidance')

    def test_existing_forms_and_senses(self):
        a = one('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_054')
        self.assertEqual(a['source_provenance']['printed_page'],360)
        self.assertIn(n('الْمُؤَلِّفُ'),a['examples_ar'][0])
        for f,i in [('entries_nouns_commerce_20261025.json','ind_noun_commerce_20261026_048'),('entries_level4_draft_01_02.json','l4draft02_016')]:
            b = one(f,i)
            self.assertIn(n('النَّقْدَ الْأَدَبِيَّ'),b['examples_ar'][0])
            self.assertIn(n('مُؤَسَّسَةُ النَّقْدِ'),b['examples_ar'][1])
            self.assertIn(n('نَقْدًا'),b['examples_ar'][2])
