import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']

class Print339RightTail(unittest.TestCase):
    def test_five_restorations_and_printed_references(self):
        rows={e['arabic']:e for e in read('entries_bayna_print339_right_tail_20261217.json')}
        self.assertEqual(list(rows),['مَنَاصٌ','مَنَاصِبُ','مُنَاضِلٌ','مَنَاطِقُ','مَنَاظِرُ'])
        for word,ref in [('مَنَاصِبُ','مَنْصِبٌ'),('مَنَاطِقُ','مِنْطَقَةٌ'),('مَنَاظِرُ','مَنْظَرٌ')]:
            self.assertEqual(rows[word]['source_provenance']['cross_reference'],ref)
            self.assertEqual(rows[word]['example_evidence'],['editorial_example_i3rab_reviewed'])
        self.assertEqual(rows['مَنَاصٌ']['examples_ar'][1],norm('وَلَاتَ حِينَ مَنَاصٍ'))
    def test_rites_keeps_old_id_and_quran_stops_after_nasikuh(self):
        e=next(x for x in read('entries_bayna_textbook_v2u11_20261210.json') if x['id']=='bayna_textbook_v2u11_058')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['source_provenance']['quran_reference'],'22:67')
        self.assertEqual(e['examples_ar'][1],norm('لِكُلِّ أُمَّةٍ جَعَلْنَا مَنْسَكًا هُمْ نَاسِكُوهُ'))
        self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')
