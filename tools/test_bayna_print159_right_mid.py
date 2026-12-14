import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
NEW='entries_bayna_print159_right_mid_20261214.json'
def entry(f,i):
    return next(e for e in json.loads((ROOT/f).read_text())['entries'] if e['id']==i)
def n(s):
    return normalize('NFC',s)

class BaynaPrint159RightMidTest(unittest.TestCase):
    def test_exact_printed_verb_forms_are_distinct(self):
        a=entry(NEW,'bayna_print159_20261214_003')
        b=entry('entries_bayna_textbook_v3u10_20261210.json','bayna_textbook_v3u10_027')
        self.assertEqual((a['arabic'],b['arabic']),('رَقَى','رَقِيَ'))
        self.assertEqual([x['source_provenance']['printed_present'] for x in (a,b)],['يَرْقِي','يَرْقَى'])
        self.assertEqual(a['source_provenance']['printed_masdars'],list(map(n,['رَقْيًا','رُقْيَةً','رُقِيًّا'])))
        self.assertEqual(b['source_provenance']['quran_reference'],'17:93')
        self.assertEqual(b['book_reference']['printed_glossary_position'],27)

    def test_quotation_parallels_and_noun_cross_reference_are_separate(self):
        a=entry(NEW,'bayna_print159_20261214_003')
        b=entry(NEW,'bayna_print159_20261214_005')
        self.assertTrue(all('not_hadith_quote' in x for x in a['example_evidence'][:2]))
        self.assertEqual(b['source_provenance']['cross_reference'],'رَقَى')
        self.assertTrue(all(x=='editorial_example_i3rab_reviewed' for x in b['example_evidence']))
