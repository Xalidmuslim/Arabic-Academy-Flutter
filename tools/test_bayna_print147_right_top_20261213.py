import unittest
from test_bayna_print125_20261213 import all_rows,n
class Print147RightTop(unittest.TestCase):
    def test_exact_print_heads_gate(self):
        rows=[e for e in all_rows() if e.get('source_provenance',{}).get('printed_page')==147 and e['source_provenance'].get('print_segment')=='right_top']
        self.assertEqual(len(rows),3)
        self.assertEqual({e['source_provenance']['printed_headword'] for e in rows},set(map(n,'ذَبِيحَةٌ ذِرَاعٌ ذَرَفَ'.split())))
        for e in rows:
            self.assertEqual(e['source_provenance']['pdf_page'],151)
            self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
    def test_exact_quote_and_variant_definitions(self):
        ids={e['id']:e for e in all_rows()}
        forearm=ids['bayna_print147_20261213_002']
        self.assertIn(n('إِلَى طَرَفِ الْإِصْبَعِ الْوُسْطَى'),forearm['meaning_ar'])
        self.assertIn(n('إِلَى الرُّسْغِ'),forearm['usage_note_ar'])
        self.assertIn(n('وَكَلْبُهُمْ بَاسِطٌ ذِرَاعَيْهِ بِالْوَصِيدِ لَوِ اطَّلَعْتَ عَلَيْهِمْ لَوَلَّيْتَ مِنْهُمْ فِرَارًا.'),forearm['examples_ar'])
        tear=ids['bayna_textbook_v3u10_023']
        self.assertEqual(tear['source_provenance']['hadith_reference'],'Sahih al-Bukhari 5050')
        self.assertIn(n('فَإِذَا عَيْنَاهُ تَذْرِفَانِ.'),tear['examples_ar'])
