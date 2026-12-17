import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print347Left(unittest.TestCase):
    def test_exact_quote_boundaries_and_printed_redirect(self):
        r=rows('entries_bayna_print347_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n('مَيْسَرَةٌ'),n('مِيقَاتٌ')])
        self.assertEqual(r[0]['examples_ar'][1],n('وَإِنْ كَانَ ذُو عُسْرَةٍ فَنَظِرَةٌ إِلَى مَيْسَرَةٍ'))
        self.assertEqual(r[1]['examples_ar'][2],n('فَتَمَّ مِيقَاتُ رَبِّهِ أَرْبَعِينَ لَيْلَةً'))
        a=next(x for x in rows('entries_bayna_textbook_v3u11_20261210.json') if x['id']=='bayna_textbook_v3u11_050')
        self.assertEqual(a['source_provenance']['printed_parallel_headword'],n('مَوْعِدٌ'))
        self.assertEqual(a['source_provenance']['cross_reference'],n('مَوْعِدٌ'))
    def test_mayl_and_meel_stay_distinct(self):
        r=rows('entries_bayna_print347_left_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n('مَيْلٌ'),n('مِيلٌ'),n('مَيْمُونٌ')])
        self.assertIn('١٦٠٩',r[1]['meaning_ar'])
        self.assertIn(n('رَغْبَةٌ'),r[0]['meaning_ar'])
        self.assertEqual(r[2]['antonyms'],[n('مَشْؤُومٌ')])
    def test_port_plural_print_and_textbook_plural(self):
        a=next(x for x in rows('entries_nouns_transport_20261025.json') if x['id']=='ind_noun_transport_20261026_088')
        self.assertEqual(a['examples_ar'][0],n('فِي بِلَادِنَا خَمْسَةُ مَوَانٍ.'))
        b=next(x for x in rows('entries_bayna_textbook_v4u06_20261211.json') if x['id']=='bayna_textbook_v4u06_038')
        self.assertEqual(b['source_provenance']['cross_reference'],n('مَيْلٌ'))
