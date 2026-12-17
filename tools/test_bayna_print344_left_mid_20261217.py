import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print344Middle(unittest.TestCase):
    def test_exact_printed_plural_cross_references(self):
        r=rows('entries_bayna_print344_left_mid_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مَوَائِدُ','مَوَابِقُ','مَوَاثِيقُ'])
        self.assertEqual([x['source_provenance']['cross_reference'] for x in r],['مَائِدَةٌ','مَوْبِقٌ','مِيثَاقٌ'])
        self.assertIn('مُوبِقَاتٌ',r[1]['usage_note_ar'])
        self.assertTrue(all(x['example_evidence']==['editorial_example_i3rab_reviewed'] for x in r))

    def test_confrontation_examples_retain_textbook_provenance(self):
        w=next(x for x in rows('entries_bayna_textbook_v3u12_20261210.json') if x['id']=='bayna_textbook_v3u12_053')
        self.assertTrue(w['book_references'])
        self.assertEqual(w['source_provenance']['printed_page'],344)
        self.assertEqual(w['example_evidence'],['printed_source_example']*2+['editorial_example_i3rab_reviewed'])
        self.assertIn(n('تَحْتَاجُ مُوَاجَهَةُ الْمُشْكِلَةِ إِلَى صَبْرٍ.'),w['examples_ar'])
