import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(x):
    return normalize('NFC',x)

class BaynaPrint156RightBottomTest(unittest.TestCase):
    def test_variant_headings_do_not_change_textbook_positions(self):
        rows=[
            ('entries_bayna_textbook_v4u12_20261212.json','bayna_textbook_v4u12_026',['رِضًا','رِضَى'],'رَضِيَ',26),
            ('entries_bayna_textbook_v3u16_20261208.json','bayna_textbook_v3u16_030',['رَضَاعَةٌ','رِضَاعَةٌ'],'رَضَعَ',30),
        ]
        for file, ident, heads, target, position in rows:
            e=get(file,ident)
            p=e['source_provenance']
            self.assertEqual(p['printed_headword_variants'],heads)
            self.assertEqual(p['cross_reference'],target)
            self.assertEqual(p['pdf_page'],160)
            self.assertEqual(e['book_references'][0]['printed_glossary_position'],position)
            self.assertTrue(all(x!='printed_source_example' for x in e['example_evidence']))

    def test_last_row_continues_at_top_of_left_column(self):
        e=get('entries_bayna_print156_right_bottom_20261214.json','bayna_print156_20261214_006')
        p=e['source_provenance']
        self.assertEqual(e['arabic'],'رَضَخَ')
        self.assertEqual(p['continues_at'],'left_top_same_printed_page')
        self.assertEqual(p['printed_present'],'يَرْضَخُ')
        self.assertEqual(e['example_evidence'][1],'printed_source_example')
        self.assertEqual(e['examples_ar'][1],n('رَضَخَتِ الدُّوَلُ الصَّغِيرَةُ لِشُرُوطِ الدُّوَلِ الْكُبْرَى.'))
