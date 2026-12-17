import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'

def n(s):
    return u.normalize('NFC', s)

def rows(f):
    return json.loads((D / f).read_text())['entries']

def one(f, k):
    return next(x for x in rows(f) if x['id'] == k)

class Print360RightTop(unittest.TestCase):
    def test_restored_forms_and_scan_examples(self):
        a,b,c = rows('entries_bayna_print360_right_top_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c)], list(map(n, ['نَفْسِيٌّ','نَفَضَ','نَفْطِيٌّ'])))
        self.assertIn(n('يَنْفُضُ'), b['grammar'][0])
        self.assertEqual(b['example_evidence'][:2], ['printed_source_example','editorial_example_i3rab_reviewed'])
        self.assertIn(n('لِآخَرَ'), c['examples_ar'][0])

    def test_existing_ids_and_distinct_readings(self):
        a = one('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_026')
        b = one('entries_level2_13_14.json','l2u13_014')
        c = one('entries_bayna_textbook_v2u12_20261210.json','bayna_textbook_v2u12_051')
        for x in (a,b,c):
            self.assertEqual((x['source_provenance']['printed_page'],x['source_provenance']['pdf_page']), (360,363))
            self.assertTrue(x['book_references'])
        self.assertIn(n('الرُّوحُ'), ' '.join(a['additional_meanings_ar']))
        self.assertIn(n('النِّفْطَ'), b['grammar'][0])
        self.assertEqual(c['example_evidence'][2],'printed_quran_full_verse')
        self.assertIn(n('ضَرَّ'), c['antonyms'])
