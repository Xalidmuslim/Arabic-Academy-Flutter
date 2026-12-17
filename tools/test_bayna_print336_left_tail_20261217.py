import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print336LeftTail(unittest.TestCase):
    def test_domain_and_angel_are_distinct_and_exact(self):
        domain, angel = read('entries_bayna_print336_left_tail_20261217.json')
        self.assertEqual((domain['arabic'],angel['arabic']),('مُلْكٌ','مَلَكٌ'))
        self.assertTrue(domain['examples_ar'][0].startswith(norm('هَذِهِ السَّاعَةُ مُلْكِي')))
        self.assertIn('مِلْكٌ',domain['grammar'][0])
        self.assertEqual(angel['source_provenance']['example_continuation_pdf_page'],340)
        self.assertEqual(angel['source_provenance']['quran_reference'],'6:8')
        self.assertTrue(angel['examples_ar'][0].endswith(norm('لَقُضِيَ الْأَمْرُ ثُمَّ لَا يُنْظَرُونَ')))

    def test_king_and_owning_are_distinct_and_keep_textbook_paths(self):
        a=get('entries_bayna_textbook_v4u08_20261211.json','bayna_textbook_v4u08_046')
        b=get('entries_bayna_textbook_v2u09_20261210.json','bayna_textbook_v2u09_062')
        self.assertEqual((a['arabic'],b['arabic']),('مَلِكٌ','مَلَكَ'))
        self.assertTrue(a['book_references'] and b['book_references'])
        self.assertEqual(a['examples_ar'][0],norm('مَلِكِ النَّاسِ ۝ إِلَهِ النَّاسِ'))
        self.assertEqual(a['examples_ar'][2],norm('وَكَانَ وَرَاءَهُمْ مَلِكٌ يَأْخُذُ كُلَّ سَفِينَةٍ غَصْبًا'))
        self.assertEqual(b['example_evidence'][:2],['printed_source_example']*2)
