import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
NEW='entries_bayna_print157_left_end_20261214.json'

def entry(file, ident):
    return next(e for e in json.loads((ROOT/file).read_text())['entries'] if e['id']==ident)

class BaynaPrint157LeftEndTest(unittest.TestCase):
    def test_motion_verb_has_its_own_headword_and_dual_subject(self):
        e=entry(NEW,'bayna_print157_20261214_008')
        self.assertEqual(e['arabic'],'رَفَّ')
        self.assertEqual(e['source_provenance']['printed_present'],'يَرِفُّ')
        self.assertEqual(e['source_provenance']['printed_masdars'],['رَفًّا','رَفِيفًا'])
        self.assertEqual(e['examples_ar'][0],normalize('NFC','يَرِفُّ جَنَاحَا الطَّائِرِ.'))
        self.assertIn(f'assets/data/{NEW}',(ROOT/'corpus_manifest.json').read_text())

    def test_existing_shelf_keeps_id_and_printed_plural_only(self):
        e=entry('entries_practical_home_20261025.json','editorial_home_20261025_011')
        self.assertEqual(e['arabic'],'رَفٌّ')
        self.assertEqual(e['source_provenance']['printed_plurals'],['رُفُوفٌ'])
        self.assertIn('رِفَافٌ',e['grammar'][0])
        self.assertEqual(e['examples_ar'][0],normalize('NFC','ضَعِ الْكُتُبَ عَلَى الرَّفِّ.'))
        self.assertEqual(e['book_references'],[])
        self.assertEqual(len(e['additional_meanings_ar']),1)
