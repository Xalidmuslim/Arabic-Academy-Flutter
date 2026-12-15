"""Protect the reviewed left-top sequence and verified print cross-references."""
import json
import unicodedata
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets' / 'data'
n = lambda s: unicodedata.normalize('NFC', s)

class Print215LeftTopTest(unittest.TestCase):
    def test_scoped_restorations_and_preserved_id(self):
        chunk = 'entries_bayna_print215_left_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}', json.loads((D/'corpus_manifest.json').read_text())['files'])
        data = json.loads((D / chunk).read_text())
        self.assertEqual((data['printed_page'], data['pdf_page'], data['print_column']), (215, 219, 'left'))
        rows = data['entries']
        self.assertEqual([(r['id'], r['arabic']) for r in rows], [
            (f'bayna_print215_20261215_{i}', n(h)) for i, h in enumerate(
                ['طَرَقَ', 'طُرُقٌ', 'طُرُقَاتٌ', 'طُرُودٌ'], 252
            )
        ])
        self.assertEqual([r['source_provenance']['cross_reference'] for r in rows[1:]], [
            n('طَرِيقَةٌ'), n('طَرِيقٌ'), n('طَرْدٌ'),
        ])
        for row in rows:
            self.assertEqual(len(row['examples_ar']), len(row['example_evidence']))
        self.assertIn(n('يَطْرُقُ'), rows[0]['grammar'][0])
        self.assertIn(n('جَمْعُ «طُرُقٍ»'), rows[2]['grammar'][0])
        original = json.loads((D / 'entries_level3_07_08.json').read_text())
        joke, = [r for r in original['entries'] if r['id'] == 'l3u08_002']
        self.assertEqual(joke['arabic'], n('طُرْفَةٌ'))
        self.assertEqual(joke['source_provenance']['printed_page'], 215)
        self.assertEqual(joke['example_evidence'][:2], ['printed_source_example'] * 2)
