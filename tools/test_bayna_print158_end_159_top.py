import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
NEW='entries_bayna_print159_right_open_20261214.json'

def n(s):
    return normalize('NFC',s)

def entry(fn,i):
    return next(e for e in json.loads((ROOT/fn).read_text())['entries'] if e['id']==i)

class BaynaPrint158End159TopTest(unittest.TestCase):
    def test_sleep_lemma_crosses_printed_page_boundary_once(self):
        e=entry(NEW,'bayna_print159_20261214_018')
        self.assertEqual(e['arabic'],'رَقَدَ')
        p=e['source_provenance']
        self.assertEqual((p['printed_page'],p['continuation_printed_page']),(158,159))
        self.assertEqual(p['example_printed_pages'],[[158,159],[159],[159]])
        self.assertEqual(e['examples_ar'][0],n('رَقَدَ طَوَالَ اللَّيْلِ وَجُزْءًا مِنَ النَّهَارِ.'))

    def test_patch_and_digit_keep_editorial_origin_and_textbook_index(self):
        a=entry('entries_practical_textiles_20261025.json','editorial_textiles_20261025_024')
        b=entry('entries.json','level1_topic1_028')
        for x in (a,b):
            self.assertEqual((x['source_provenance']['printed_page'],x['source_provenance']['print_column']),(159,'right'))
        self.assertEqual(a['source_provenance']['printed_plurals'],['رِقَاعٌ'])
        self.assertEqual(a['example_evidence'][0],'printed_source_pedagogical_example_with_historical_parallel_not_hadith_quote')
        self.assertEqual(b['source_provenance']['printed_plurals'],['أَرْقَامٌ'])
        self.assertEqual(b['book_reference']['index'],28)
        # The print article illustrates the definition, while the student book
        # supplies a separate dialogue question. Neither is editorial prose.
        self.assertFalse(any(x.startswith('printed_') for x in b['example_evidence']))
        self.assertEqual(len(b['examples_ar']), len(b['example_evidence']))
        examples=dict(zip(b['examples_ar'], b['example_evidence']))
        self.assertEqual(examples.pop(n('مَا رَقْمُ شَقَّتِكَ؟')), 'textbook_source_example')
        self.assertTrue(examples)
        self.assertTrue(all(x=='editorial_example_i3rab_reviewed' for x in examples.values()))
