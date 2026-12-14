import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id'] == ident)

class BaynaPrint176JoinTests(unittest.TestCase):
    def test_scanned_bridge_and_existing_textbook_provenance(self):
        file = 'entries_bayna_print176_columns_join_20261214.json'
        self.assertIn(file, (ROOT/'corpus_manifest.json').read_text())
        naive = get(file, 'bayna_print176_20261214_010')
        joy = get('entries_bayna_textbook_v4u12_20261212.json', 'bayna_textbook_v4u12_029')
        secret = get('entries_bayna_textbook_v3u14_20261207.json', 'bayna_textbook_v3u14_047')
        self.assertEqual(naive['examples_ar'][0], normalize('NFC', 'فِي آرَاءِ الْأَطْفَالِ سَذَاجَةٌ؛ فَهُمْ يَنْظُرُونَ إِلَى الْعَالَمِ مِنْ خِلَالِ خَيَالِهِمْ.'))
        self.assertEqual(naive['source_provenance']['print_column'], 'right')
        for entry, position, quotes in [(joy,29,2),(secret,47,1)]:
            self.assertEqual(entry['book_reference']['printed_glossary_position'], position)
            self.assertEqual(entry['source_provenance']['print_column'], 'left')
            self.assertEqual(entry['source_provenance']['printed_page'], 176)
            self.assertEqual(entry['example_evidence'].count('printed_quran_excerpt'), quotes)
