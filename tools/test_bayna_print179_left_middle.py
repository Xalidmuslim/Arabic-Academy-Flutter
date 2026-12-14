import json
import unittest
from pathlib import Path
class Print179LeftMiddleTest(unittest.TestCase):
    def test_exact_witnesses_and_preserved_index(self):
        for file, entry_id, q, position in [
            ('entries_verbs_home_20261025.json','editorial_verbs_home_20261025_043','56:31',48),
            ('entries_bayna_textbook_v3u11_20261210.json','bayna_textbook_v3u11_029','7:154',29)
        ]:
            entries = json.loads((Path('assets/data') / file).read_text())['entries']
            e = next(row for row in entries if row['id'] == entry_id)
            self.assertIn('source_provenance', e)
            self.assertEqual(e['source_provenance']['print_segment'], 'left_middle')
            self.assertEqual(e['source_provenance']['quran_reference'], q)
            self.assertEqual(e['book_references'][0]['printed_glossary_position'], position)
