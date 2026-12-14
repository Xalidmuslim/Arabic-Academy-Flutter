import json
import unittest
from pathlib import Path
class Print179LeftBottomTest(unittest.TestCase):
    def test_distinct_lexemes_and_preserved_index(self):
        manifest = Path('assets/data/corpus_manifest.json').read_text()
        name = 'entries_bayna_print179_left_bottom_20261214.json'
        self.assertIn(name, manifest)
        rows = json.loads((Path('assets/data') / name).read_text())['entries']
        self.assertEqual([r['id'][-3:] for r in rows], ['013', '015', '016'])
        self.assertEqual(rows[1]['arabic'], 'سَكِرَ')
        self.assertEqual(rows[2]['source_provenance']['cross_reference'], 'سِكَّةٌ')
        current = json.loads(Path('assets/data/entries.json').read_text())['entries']
        r = next(x for x in current if x['id'] == 'l1u9_022')
        self.assertEqual(r['book_references'][0]['printed_glossary_position'], 21)
        self.assertEqual(r['source_provenance']['printed_page'], 179)
