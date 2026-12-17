from pathlib import Path
import json
import unittest
from unicodedata import normalize

D=Path(__file__).resolve().parents[1]/'assets/data'
F='entries_bayna_print371_left_tail_20261217.json'
def n(s): return normalize('NFC',s)
def rows(f): return json.loads((D/f).read_bytes())['entries']

class Print371LeftTail(unittest.TestCase):
    def test_restored_forms_and_cross_references(self):
        rr=rows(F)
        self.assertEqual([x['arabic'] for x in rr],list(map(n,['هُوَاةٌ','هَوَاجِسُ','هَوَامُّ','هَوَامِدُ','هَوَانٌ'])))
        self.assertEqual([x['source_provenance']['cross_reference'] for x in [rr[0],rr[2],rr[3]]],list(map(n,['هَاوٍ','هَامَّةٌ','هَامِدٌ'])))
        self.assertEqual([x['id'] for x in rr],[f'bayna_print371_left_tail_20261217_{i}' for i in range(1865,1870)])
    def test_parallel_scan_and_poetry(self):
        a,b,c,d,e=rows(F)
        self.assertEqual(c['source_provenance']['parallel_scan_pdf_page'],375)
        self.assertEqual(c['source_provenance']['parallel_scan_sha256'],'af6729510f9a1c6076952542909a38859f87a8577cb6171b0b9c17e54c6d94f6')
        self.assertEqual(e['examples_ar'],[n('مَنْ يَهُنْ يَسْهُلِ الْهَوَانُ عَلَيْهِ')])
    def test_hobby_print_continuation_keeps_original_id(self):
        h=next(x for x in rows('entries.json') if x['id']=='l1u12_001')
        self.assertTrue(h['book_references'])
        self.assertEqual(h['source_provenance']['printed_examples_page'],372)
        self.assertTrue(set(map(n,['مَا هِوَايَتُكَ؟','هِوَايَتِي الْقِرَاءَةُ.']))<=set(h['examples_ar']))
if __name__=='__main__': unittest.main()
