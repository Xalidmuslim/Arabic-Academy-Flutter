import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint173RightOpenTest(unittest.TestCase):
    def test_existing_id_and_two_new_verified_headwords(self):
        old = json.loads((D / 'entries_level3_09_10.json').read_text())['entries']
        equal = next(e for e in old if e['id'] == 'l3u09_028')
        self.assertIn(equal['book_reference'], equal['book_references'])
        self.assertEqual(equal['source_provenance']['quran_reference'], '18:96')
        new_path = 'entries_bayna_print173_right_top_20261214.json'
        self.assertIn(new_path, (D / 'corpus_manifest.json').read_text())
        rows = json.loads((D / new_path).read_text())['entries']
        self.assertEqual([e['arabic'] for e in rows], [normalize('NFC', s) for s in ('سَايَرَ', 'سَبَّ')])
        self.assertEqual([e['source_provenance']['pdf_page'] for e in rows], [177, 177])
        self.assertEqual(rows[1]['source_provenance']['quran_reference'], '6:108')
        self.assertTrue(rows[1]['examples_ar'][1].endswith('بِغَيْرِ عِلْمٍ'))
        self.assertEqual(rows[1]['example_evidence'][1], 'printed_quran_excerpt')
