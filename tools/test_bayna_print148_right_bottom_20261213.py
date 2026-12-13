import unittest
from test_bayna_print125_20261213 import all_rows,n
class Print148RightBottom(unittest.TestCase):
    def test_exact_print_heads_gate(self):
        rows=[e for e in all_rows() if e.get('source_provenance',{}).get('printed_page')==148 and e['source_provenance'].get('print_segment')=='right_bottom']
        self.assertEqual(len(rows),4)
        self.assertEqual({e['source_provenance']['printed_headword'] for e in rows},set(map(n,['ذَهَبَ','الذَّهَبُ الْأَبْيَضُ','الذَّهَبُ الْأَسْوَدُ','ذَهَبِيٌّ'])))
        for e in rows:
            self.assertEqual(e['source_provenance']['pdf_page'],152)
            self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
    def test_base_preserved_and_form_iv_witness(self):
        ids={e['id']:e for e in all_rows()}
        a=ids['demo26']
        self.assertEqual(a['arabic'],'ذَهَبَ')
        self.assertEqual(a['source_provenance']['additional_quran_witness_verb_form'],n('أَذْهَبَ'))
        self.assertIn(n('إِنَّمَا يُرِيدُ اللَّهُ لِيُذْهِبَ عَنْكُمُ الرِّجْسَ أَهْلَ الْبَيْتِ.'),a['examples_ar'])
        self.assertEqual(ids['bayna_print148_20261213_009']['source_provenance']['continuation_print_column'],'left')
