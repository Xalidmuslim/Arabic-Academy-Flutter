import unittest
from test_bayna_print125_20261213 import all_rows,n
class Print147LeftTop(unittest.TestCase):
    def test_exact_print_heads(self):
        rows=[e for e in all_rows() if e.get('source_provenance',{}).get('printed_page')==147 and e['source_provenance'].get('print_segment')=='left_top']
        self.assertEqual(len(rows),5)
        self.assertEqual({e['source_provenance']['printed_headword'] for e in rows},set(map(n,'ذَقَنٌ ذَكَاءٌ ذِكْرٌ ذَكَرَ ذَكَرٌ'.split())))
        for e in rows:
            self.assertEqual(e['source_provenance']['pdf_page'],151)
            self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
    def test_homographs_have_distinct_use_and_citations(self):
        ids={e['id']:e for e in all_rows()}
        expected={'bayna_print147_20261213_008':'17:109','l2u11_013':'38:1','bayna_textbook_v2u15_027':'18:24','bayna_print147_20261213_012':'3:36'}
        for i,q in expected.items(): self.assertEqual(ids[i]['source_provenance']['quran_reference'],q)
        self.assertIn(n('أُنْثَى'),ids['bayna_print147_20261213_012']['meaning_ar'])
