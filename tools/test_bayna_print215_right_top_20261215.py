"""Preserve scanned headwords and prevent morphology mixups on print p. 215."""
import json
import unicodedata
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets' / 'data'
n = lambda s: unicodedata.normalize('NFC', s)
NAME = 'entries_bayna_print215_right_top_20261215.json'

class Print215RightTopTest(unittest.TestCase):
    def test_scoped_headwords_and_examples(self):
        manifest = json.loads((D / 'corpus_manifest.json').read_text())
        self.assertIn(f'assets/data/{NAME}', manifest['files'])
        obj = json.loads((D / NAME).read_text())
        self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (215, 219, 'right'))
        rows = obj['entries']
        self.assertEqual([(r['id'], r['arabic']) for r in rows], [
            (f'bayna_print215_20261215_{i}', n(h)) for i, h in enumerate(
                ['طَرَأَ','طُرًّا','طَرَائِقُ','طَرَافَةٌ','طَرِبَ','طَرَحَ'], 243)
        ])
        for row in rows:
            self.assertEqual(len(row['examples_ar']), len(row['example_evidence']))
            self.assertEqual(row['source_provenance']['printed_headword'], row['arabic'])
        self.assertIn(n('طَرْءًا وَطُرُوءًا'), rows[0]['grammar'][0])
        self.assertEqual(rows[2]['source_provenance']['cross_reference'], n('طَرِيقَةٌ'))
        self.assertEqual(rows[2]['example_evidence'], ['editorial_example_i3rab_reviewed'] * 2)
        self.assertIn(n('طَرِبَ، يَطْرَبُ'), rows[4]['grammar'][0])
        self.assertIn(n('طَرَحَ، يَطْرَحُ'), rows[5]['grammar'][0])
        self.assertEqual(rows[5]['example_evidence'],
                         ['printed_source_example', 'editorial_example_i3rab_reviewed'])
