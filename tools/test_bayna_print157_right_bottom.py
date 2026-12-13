import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(x):
    return normalize('NFC',x)

class BaynaPrint157RightBottomTest(unittest.TestCase):
    def test_pastoral_verb_keeps_two_senses_and_distinct_source_kinds(self):
        a=get('entries_level3_09_10.json','l3u10_025')
        self.assertIn('رِعَايَةً',a['source_provenance']['printed_masdars'])
        self.assertEqual(a['source_provenance']['quran_reference'],'57:27')
        self.assertEqual(a['examples_ar'][2],n('فَمَا رَعَوْهَا حَقَّ رِعَايَتِهَا'))
        self.assertEqual(a['example_evidence'][3],'printed_source_pedagogical_paraphrase_not_verbatim_hadith')
        self.assertTrue(a['book_references'])
        b=get('entries_editorial_agriculture_20261026.json','editorial_agriculture_20261026_070')
        self.assertEqual(b['source_provenance']['cross_reference'],'رَعَى')

    def test_last_printed_rows_keep_their_lexical_identity(self):
        file='entries_bayna_print157_right_bottom_20261214.json'
        a=get(file,'bayna_print157_20261214_005')
        b=get(file,'bayna_print157_20261214_006')
        self.assertEqual(a['examples_ar'][0],n('ذَهَبَ الْإِيثَارُ مَعَ الرَّعِيلِ الْأَوَّلِ.'))
        self.assertEqual(b['arabic'],'رُغَاءٌ')
        self.assertEqual(b['source_provenance']['pdf_page'],161)
        self.assertEqual(b['additional_meaning_evidence'][0]['type'],'independent_source_not_in_printed_headword')
