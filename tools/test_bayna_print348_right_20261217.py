import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print348Right(unittest.TestCase):
    def test_heads_after_letter_table_and_jussive_form(self):
        r=rows('entries_bayna_print348_right_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n('نَأَى'),n('نَائِبٌ'),n('نَائِبَةٌ')])
        self.assertTrue(r[0]['examples_ar'][1].startswith(n('لَا تَنْأَ عَنْ وَطَنِكَ')))
        self.assertEqual(r[0]['examples_ar'][2],n('وَهُمْ يَنْهَوْنَ عَنْهُ وَيَنْأَوْنَ عَنْهُ'))
        self.assertIn(n('نُوَّابٌ'),r[1]['grammar'][0]); self.assertIn(n('نَوَائِبُ'),r[2]['grammar'][0])
    def test_sleeping_article_keeps_existing_id_and_full_quote(self):
        r=next(x for x in rows('entries_bayna_textbook_v2u03_20261210.json') if x['id']=='bayna_textbook_v2u03_064')
        self.assertEqual(r['examples_ar'][1],n('فَطَافَ عَلَيْهَا طَائِفٌ مِنْ رَبِّكَ وَهُمْ نَائِمُونَ'))
        self.assertEqual(r['source_provenance']['quran_reference'],'68:19')
    def test_tooth_and_verb_and_hadith_distinct(self):
        r=rows('entries_bayna_print348_right_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n('نَابَ'),n('نَابٌ'),n('نَابِضٌ')])
        self.assertTrue(r[0]['sources'][0].endswith('/نوب'))
        self.assertTrue(r[1]['sources'][0].endswith('/نيب'))
        self.assertEqual(r[1]['examples_ar'][1],n('أَكْلُ كُلِّ ذِي نَابٍ مِنَ السِّبَاعِ حَرَامٌ'))
