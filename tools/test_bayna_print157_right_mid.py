import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(x):
    return normalize('NFC',x)

class BaynaPrint157RightMidTest(unittest.TestCase):
    def test_new_heads_link_to_exact_singular_or_plural(self):
        file='entries_bayna_print157_right_mid_20261214.json'
        a=get(file,'bayna_print157_20261214_003')
        c=get(file,'bayna_print157_20261214_004')
        self.assertEqual(a['arabic'],'رِعْدِيدٌ')
        self.assertEqual(a['source_provenance']['printed_plural'],'رَعَادِيدُ')
        self.assertEqual(c['source_provenance']['cross_reference'],'رَعْدٌ')
        self.assertEqual(c['source_provenance']['pdf_page'],161)

    def test_printed_trembling_example_preserves_existing_book_reference(self):
        b=get('entries_bayna_textbook_v4u11_20261211.json','bayna_textbook_v4u11_023')
        self.assertEqual(b['arabic'],'رَعْشَةٌ')
        self.assertEqual(b['examples_ar'][0],n('أَصَابَتْهُ الرَّعْشَةُ فِي أَثْنَاءِ الْحُمَّى.'))
        self.assertEqual(b['source_provenance']['printed_plural'],'رَعْشَاتٌ')
        self.assertEqual(b['book_references'][0]['printed_glossary_position'],23)
