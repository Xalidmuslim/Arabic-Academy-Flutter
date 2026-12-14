import json
from pathlib import Path
import unittest

class BaynaPrint177RightTop(unittest.TestCase):
    def test_existing_ids_and_distinct_headwords(self):
        def read(name):
            return json.loads((Path('assets/data') / name).read_text())['entries']
        beds, soon = read('entries_bayna_print177_right_top_20261214.json')
        self.assertEqual(beds['source_provenance']['cross_reference'], 'سَرِيرٌ')
        self.assertEqual(soon['source_provenance']['printed_headword'], 'سُرْعَانَ')
        for file, key in [
            ('entries_nouns_sports_recreation_20261026.json','editorial_sports_20261026_167'),
            ('entries_advanced_astronomy_20261025.json','editorial_astronomy_20261025_040'),
            ('entries_bayna_textbook_v2u15_20261210.json','bayna_textbook_v2u15_031')]:
            e = next(x for x in read(file) if x['id'] == key)
            self.assertEqual(e['source_provenance']['printed_page'], 177)
        self.assertEqual(e['book_references'][0]['printed_glossary_position'], 31)
        self.assertNotIn('أَجْدَادِنَا', ' '.join(e['examples_ar']))
