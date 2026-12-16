import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'

def read(name):
    return json.loads((D/name).read_text())

def n(s):
    return unicodedata.normalize("NFC",s)

class PrintedPage325RightTop(unittest.TestCase):
    def test_injustice_and_complaint_are_separate_senses(self):
        file="entries_bayna_print325_right_top_20261217.json"
        self.assertIn('assets/data/'+file, read('corpus_manifest.json')['files'])
        x,=read(file)['entries']
        self.assertEqual((x['arabic'],x['source_provenance']['printed_page'],x['source_provenance']['pdf_page']), ('مَظْلَمَةٌ',325,328))
        self.assertTrue(x['meaning_ar'].startswith(n('شَكْوَى')))
        self.assertTrue(x['additional_meanings_ar'][0].startswith(n('ظُلْمٌ')))
        self.assertEqual(len(x['examples_ar']),3)

    def test_exact_printed_quotation_boundaries(self):
        x=next(x for x in read('entries_bayna_textbook_v3u07_20261210.json')['entries'] if x['id']=='bayna_textbook_v3u07_034')
        self.assertEqual(x['examples_ar'][2], 'فَإِذَا هُمْ مُظْلِمُونَ')
        self.assertEqual(x['source_provenance']['quran_reference'], '36:37')
        self.assertEqual(x['example_evidence'][2], 'printed_quran_excerpt')
        x=next(x for x in read('entries_bayna_textbook_v3u12_20261210.json')['entries'] if x['id']=='bayna_textbook_v3u12_050')
        self.assertEqual(x['examples_ar'][2], n('وَاتَّقِ دَعْوَةَ الْمَظْلُومِ فَإِنَّهُ لَيْسَ بَيْنَهَا وَبَيْنَ اللَّهِ حِجَابٌ'))
        self.assertIn('https://sunnah.com/muslim:19a',x['sources'])
        self.assertEqual(x['example_evidence'][2], 'printed_hadith_excerpt')
