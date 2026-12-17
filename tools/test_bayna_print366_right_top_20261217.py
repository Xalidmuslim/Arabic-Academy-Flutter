import json
from pathlib import Path
import unittest
from unicodedata import normalize

DATA=Path(__file__).resolve().parents[1]/'assets/data'

def get(file, ident):
    return next(e for e in json.loads((DATA/file).read_text())['entries'] if e['id']==ident)

class Print366RightTop(unittest.TestCase):
    def test_book_headword_is_a_command_with_address_marker(self):
        rows=json.loads((DATA/'entries_bayna_print366_right_top_20261217.json').read_text())['entries']
        self.assertEqual(len(rows),1)
        a=rows[0]
        self.assertEqual(a['arabic'],'هَاكَ')
        self.assertIn(normalize('NFC','حَرْفُ خِطَابٍ'),a['grammar'][0])
        self.assertEqual(a['examples_ar'],['هَاكَ الْكِتَابَ يَا رَجُلُ.'])
    def test_three_existing_ids_keep_textbook_references(self):
        for f,i in [('entries_level3_07_08.json','l3u07_022'),('entries.json','l1u11_012'),
                    ('entries_bayna_textbook_v3u02_20261210.json','bayna_textbook_v3u02_036')]:
            a=get(f,i)
            self.assertTrue(a['book_references'])
            self.assertEqual(a['source_provenance']['print_segment'],'right_top')
            self.assertEqual(a['source_provenance']['printed_page'],366)
            self.assertEqual(a['example_evidence'][:2],['printed_source_example']*2)
