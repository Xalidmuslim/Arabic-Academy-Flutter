import json
import unittest
from pathlib import Path
class Print181RightTopTest(unittest.TestCase):
    def test_existing_ids_and_distinct_homographs(self):
        D = Path('assets/data')
        def row(f,id):
            return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==id)
        a=row('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_061')
        self.assertIn('source_provenance',a)
        self.assertEqual(a['source_provenance']['print_column'],'right')
        self.assertEqual(a['book_references'][0]['printed_glossary_position'],24)
        p=row('entries_bayna_textbook_v4u09_20261211.json','bayna_textbook_v4u09_029')
        self.assertEqual(p['source_provenance']['cross_reference'],'سِلْعَةٌ')
        self.assertEqual(p['book_references'][0]['printed_glossary_position'],29)
        s=row('entries.json','l1u9_018')
        self.assertEqual(s['source_provenance']['printed_page'],181)
        self.assertFalse(s['book_references'][0]['official_end_glossary_checked'])
