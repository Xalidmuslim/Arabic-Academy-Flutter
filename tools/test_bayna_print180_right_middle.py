import json
import unittest
from pathlib import Path
class Print180RightMiddleTest(unittest.TestCase):
    def test_registered_original_entries_and_quotation(self):
        manifest = Path('assets/data/corpus_manifest.json').read_text()
        name = 'entries_bayna_print180_right_middle_20261214.json'
        self.assertIn(name, manifest)
        rows = json.loads((Path('assets/data') / name).read_text())['entries']
        self.assertEqual([r['id'][-3:] for r in rows], ['003','004','005'])
        self.assertEqual(rows[1]['source_provenance']['quran_reference'], '4:102')
        self.assertEqual(rows[1]['example_evidence'][1], 'printed_quran_excerpt')
