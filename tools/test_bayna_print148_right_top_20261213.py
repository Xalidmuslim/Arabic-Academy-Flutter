import unittest
from test_bayna_print125_20261213 import all_rows,n
class Print148RightTop(unittest.TestCase):
    def test_exact_print_heads_gate(self):
        rows=[e for e in all_rows() if e.get('source_provenance',{}).get('printed_page')==148 and e['source_provenance'].get('print_segment')=='right_top']
        self.assertEqual(len(rows),5)
        self.assertEqual({e['source_provenance']['printed_headword'] for e in rows},set(map(n,'ذَمَّ ذِمَّةٌ ذَنْبٌ ذَهَابٌ ذَهَبٌ'.split())))
        for e in rows:
            self.assertEqual(e['source_provenance']['pdf_page'],152)
            self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
    def test_gold_has_parallel_witnesses_and_no_verb_merge(self):
        ids={e['id']:e for e in all_rows()}
        self.assertEqual(ids['bayna_print148_20261213_005']['source_provenance']['quran_parallel_references'],['18:31','22:23','35:33'])
        self.assertIn(n('يُحَلَّوْنَ فِيهَا مِنْ أَسَاوِرَ مِنْ ذَهَبٍ.'),ids['bayna_print148_20261213_005']['examples_ar'])
        self.assertEqual(ids['demo26']['arabic'],'ذَهَبَ')
        self.assertEqual(ids['bayna_textbook_v2u16_028']['source_provenance']['additional_quran_reference'],'39:53')
