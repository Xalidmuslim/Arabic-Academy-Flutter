import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print344Lower(unittest.TestCase):
    def test_plurals_and_printed_continuation_example(self):
        a,b,c=rows('entries_bayna_print344_left_lower_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c)],[n(x) for x in ('مَوَادُّ','مَوَاسِمُ','مُوَاصَلَةٌ')])
        self.assertEqual(a['source_provenance']['cross_reference'],n('مَادَّةٌ'))
        self.assertEqual(b['source_provenance']['cross_reference'],'مَوْسِمٌ')
        self.assertEqual(c['examples_ar'],[n('قَرَّرْنَا مُوَاصَلَةَ الرِّحْلَةِ.')])
        self.assertEqual(c['antonyms'],['انْقِطَاعٌ'])

    def test_resource_and_technical_spec_preserve_old_examples(self):
        r=next(x for x in rows('entries_level4_draft_03_04.json') if x['id']=='l4draft04_019')
        self.assertEqual(r['source_provenance']['cross_reference'],'مَوْرِدٌ')
        self.assertTrue(r['book_references'])
        self.assertIn(n('تَحْرِصُ الدَّوْلَةُ عَلَى حِفْظِ مَوَارِدِهَا.'),r['examples_ar'])
        s=next(x for x in rows('entries_nouns_commerce_20261025.json') if x['id']=='ind_noun_commerce_20261026_018')
        self.assertEqual(s['example_evidence'],['printed_source_example']*2+['editorial_example_i3rab_reviewed'])
        self.assertIn(n('قَرَأَ الْمُشْتَرِي مُوَاصَفَاتِ الْهَاتِفِ.'),s['examples_ar'])
