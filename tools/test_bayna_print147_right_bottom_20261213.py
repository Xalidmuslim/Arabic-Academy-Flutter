import unittest
from test_bayna_print125_20261213 import all_rows,n
class Print147RightBottom(unittest.TestCase):
    def test_exact_print_heads(self):
        rows=[e for e in all_rows() if e.get('source_provenance',{}).get('printed_page')==147 and e['source_provenance'].get('print_segment')=='right_bottom']
        self.assertEqual(len(rows),4)
        self.assertEqual({e['source_provenance']['printed_headword'] for e in rows},set(map(n,'ذِرْوَةٌ ذَرِّيٌّ ذُرِّيَّةٌ ذُعْرٌ'.split())))
        for e in rows:
            self.assertEqual(e['source_provenance']['pdf_page'],151)
            self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
    def test_distinct_uses_and_citation(self):
        ids={e['id']:e for e in all_rows()}
        self.assertIn(n('الذَّرَّةِ'),ids['bayna_print147_20261213_005']['meaning_ar'])
        lineage=ids['bayna_textbook_v4u03_027']
        self.assertEqual(lineage['source_provenance']['quran_reference'],'19:58')
        self.assertIn(n('مِنْ ذُرِّيَّةِ آدَمَ وَمِمَّنْ حَمَلْنَا مَعَ نُوحٍ وَمِنْ ذُرِّيَّةِ إِبْرَاهِيمَ وَإِسْرَائِيلَ.'),lineage['examples_ar'])
