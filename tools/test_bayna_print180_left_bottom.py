import json
import unittest
from pathlib import Path
class Print180LeftBottomTest(unittest.TestCase):
    def test_existing_entries_and_new_printed_verb(self):
        D = Path('assets/data')
        name = 'entries_bayna_print180_left_bottom_20261214.json'
        self.assertIn(name, (D/'corpus_manifest.json').read_text())
        def row(f,id):
            return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==id)
        self.assertEqual(row(name,'bayna_print180_20261214_013')['arabic'],'سَلَخَ')
        b = row('entries_level2_09_10.json','l2u10_013')
        self.assertEqual(b['source_provenance']['print_column'],'left')
        self.assertEqual(b['book_references'][0]['index'],13)
        r = row('entries_bayna_textbook_v3u08_20261210.json','bayna_textbook_v3u08_029')
        self.assertEqual(r['book_references'][0]['printed_glossary_position'],29)
        s = row('entries.json','l1u5_011')
        self.assertEqual(s['book_references'][0]['printed_glossary_position'],19)
        self.assertEqual(s['source_provenance']['printed_page'],180)
