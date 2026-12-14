import json
import unittest
from pathlib import Path
class Print179LeftTopTest(unittest.TestCase):
    def test_exact_print_entries_and_unchanged_textbook_link(self):
        manifest = Path('assets/data/corpus_manifest.json').read_text()
        name = 'entries_bayna_print179_left_top_20261214.json'
        self.assertIn(name, manifest)
        rows = json.loads((Path('assets/data') / name).read_text())['entries']
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]['source_provenance']['pdf_page'], 183)
        self.assertTrue(rows[0]['example_evidence'][1].startswith('printed_hadith_excerpt'))
        current = json.loads(Path('assets/data/entries.json').read_text())['entries']
        r = next(x for x in current if x['id'] == 'l2u04_039')
        self.assertEqual(r['book_references'][0]['printed_glossary_position'], 29)
        self.assertEqual(r['source_provenance']['cross_reference'], 'سَاكِنٌ')
