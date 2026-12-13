import unittest
from test_bayna_print125_20261213 import all_rows,n
class Print146Left(unittest.TestCase):
    def test_exact_print_heads(self):
        rows=[e for e in all_rows() if e.get('source_provenance',{}).get('printed_page')==146 and e['source_provenance'].get('print_column')=='left']
        self.assertEqual(len(rows),8)
        self.assertEqual({e['source_provenance']['printed_headword'] for e in rows},set(map(n,'ذَاكِرٌ ذَاكِرَةٌ ذَاهِبٌ ذُبَابٌ ذُبَابَةٌ ذَبَحَ ذَبَلَ'.split())))
        for e in rows:
            self.assertEqual(e['source_provenance']['pdf_page'],150)
            self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
    def test_plural_cross_reference_and_wilting_variants(self):
        ids={e['id']:e for e in all_rows()}
        self.assertEqual(ids['bayna_textbook_v2u10_028']['source_provenance']['cross_reference'],n('ذُبَابَةٌ'))
        self.assertEqual(ids['editorial_verbs_nature_20261025_069']['arabic'],'ذَبُلَ')
        self.assertEqual(ids['bayna_print146_20261213_012']['arabic'],'ذَبَلَ')
        self.assertEqual(ids['l1u14_022']['source_provenance']['quran_reference'],'2:67')
