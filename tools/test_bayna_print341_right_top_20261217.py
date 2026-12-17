import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print341RightTop(unittest.TestCase):
    def test_house_and_textile_keep_existing_ids(self):
        for f,i in [('entries_bayna_textbook_v4u16_20261212.json','bayna_textbook_v4u16_047'),('entries_practical_textiles_20261025.json','editorial_textiles_20261025_088')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(341,344))
            self.assertEqual(e['example_evidence'][0],'printed_source_example')
            if i.startswith('bayna_'):
                self.assertTrue(e['book_references'])
                self.assertIn('كَمْ غُرْفَةً فِي مَنْزِلِكَ؟',e['examples_ar'])
    def test_rites_and_rank_evidence(self):
        r=rows('entries_bayna_print341_right_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مَنْزِلَةٌ','مَنْسَكٌ'])
        self.assertNotIn('وَدَعَهُ',r[0]['examples_ar'][1])
        self.assertIn('بِلَفْظٍ مُقَارِبٍ',r[0]['source_provenance']['hadith_parallel'])
        self.assertEqual(r[1]['examples_ar'][1],n('لِكُلِّ أُمَّةٍ جَعَلْنَا مَنْسَكًا هُمْ نَاسِكُوهُ'))
        self.assertEqual(r[1]['example_evidence'][1],'printed_quran_excerpt')
