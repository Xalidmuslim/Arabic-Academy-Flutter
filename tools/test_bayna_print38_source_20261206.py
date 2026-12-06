import json
from pathlib import Path
import unicodedata
import unittest

class TestPage38(unittest.TestCase):
    def test_new_heads_and_no_repeated_continuation(self):
        manifest = json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        new = 'assets/data/entries_bayna_print38_20261206.json'
        self.assertIn(new, manifest)
        rows = json.loads(Path(new).read_text())['entries']
        self.assertEqual(
            [unicodedata.normalize('NFC', s) for s in ('إِيَّا', 'آيَاتٌ', 'أَيَادٍ', 'أَيَّامٌ')],
            [e['arabic'] for e in rows[:4]],
        )
        self.assertEqual(len({e['id'] for e in rows}), len(rows))
        for row in rows[:4]:
            self.assertEqual((row['source_provenance']['printed_page'], row['source_provenance']['pdf_page']), (38, 42))
        self.assertIn('نَسْتَعِينُ', rows[0]['examples_ar'][0])
        self.assertEqual(rows[1]['source_provenance']['cross_reference'], 'آيَةٌ')
        self.assertEqual(rows[2]['source_provenance']['cross_reference'], 'يَدٌ')
        self.assertEqual(rows[3]['source_provenance']['cross_reference'], 'يَوْمٌ')
        self.assertNotIn('أَيٌّ', [row['arabic'] for row in rows])
