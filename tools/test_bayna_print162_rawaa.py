import json
from pathlib import Path
import unittest

class BaynaPrint162RawaaTest(unittest.TestCase):
    def test_existing_narration_id_has_both_printed_senses_and_keeps_links(self):
        ds = json.loads(Path('assets/data/entries_level3_03_04.json').read_text())['entries']
        e = next(e for e in ds if e['id'] == 'l3u04_031')
        self.assertEqual(e['source_provenance']['printed_masdars'], ['رِوَايَةٌ', 'رَيٌّ'])
        self.assertEqual(e['source_provenance']['printed_page'], 162)
        self.assertIn('رَوَى الْمُزَارِعُ زَرْعَهُ.', e['examples_ar'])
        self.assertIn("شِفَاهَةً", e["additional_meanings_ar"][0])
        self.assertEqual(e['example_evidence'][:2], ['printed_source_example'] * 2)
        self.assertEqual(e['book_references'][1]['printed_glossary_position'], 37)
