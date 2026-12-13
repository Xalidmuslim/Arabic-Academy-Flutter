import unittest
from test_bayna_print125_20261213 import all_rows,n
class Print147LeftBottom(unittest.TestCase):
    def test_exact_print_heads(self):
        rows=[e for e in all_rows() if e.get('source_provenance',{}).get('printed_page')==147 and e['source_provenance'].get('print_segment')=='left_bottom']
        self.assertEqual(len(rows),6)
        self.assertEqual({e['source_provenance']['printed_headword'] for e in rows},set(map(n,'ذِكْرَى ذِكْرَيَاتٌ ذَكِيٌّ ذُلٌّ ذَلَّ ذَلِكَ'.split())))
        for e in rows:
            self.assertEqual(e['source_provenance']['pdf_page'],151)
            self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
    def test_exact_quotes_and_noun_verb_distinction(self):
        ids={e['id']:e for e in all_rows()}
        self.assertIn(n('وَذَكِّرْ فَإِنَّ الذِّكْرَى تَنْفَعُ الْمُؤْمِنِينَ.'),ids['l3u16_005']['examples_ar'])
        self.assertEqual(ids['bayna_print147_20261213_016']['source_provenance']['cross_reference'],n('ذَلَّ'))
        self.assertEqual(ids['bayna_print147_20261213_017']['source_provenance']['printed_example_uses'],'verbal_noun_not_a_finite_verb')
        self.assertEqual(ids['bayna_textbook_v1u15_022']['source_provenance']['quran_reference'],'2:2')
