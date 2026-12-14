import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
NEW='entries_bayna_print158_left_top_20261214.json'

def n(s):
    return normalize('NFC',s)

class BaynaPrint158LeftTopTest(unittest.TestCase):
    def test_existing_kindness_keeps_both_textbook_reference_statuses(self):
        rows=json.loads((ROOT/'entries_level3_09_10.json').read_text())['entries']
        e=next(x for x in rows if x['id']=='l3u10_001')
        self.assertEqual(e['source_provenance']['print_column'],'left')
        self.assertEqual(e['source_provenance']['printed_page'],158)
        self.assertEqual(e['book_references'][1]['printed_glossary_position'],22)
        self.assertFalse(e['book_references'][0]['official_end_glossary_checked'])
        self.assertEqual(e['examples_ar'][:2],list(map(n,['اِحْمِلِ الزُّجَاجَ بِرِفْقٍ حَتَّى لَا يُكْسَرَ.','عَامِلِ الْحَيَوَانَاتِ بِرِفْقٍ.'])))

    def test_printed_plural_headings_keep_separate_search_keys(self):
        a,b=json.loads((ROOT/NEW).read_text())['entries']
        self.assertEqual((a['arabic'],b['arabic']),('رُفَقَاءُ','رُفُوفٌ'))
        self.assertEqual(a['source_provenance']['cross_reference'],'رَفِيقٌ')
        self.assertEqual(b['source_provenance']['cross_reference'],n('رَفٌّ'))
        self.assertEqual(a['example_evidence'],['editorial_example_i3rab_reviewed'])
        self.assertEqual(b['example_evidence'],['editorial_example_i3rab_reviewed'])
        self.assertIn(f'assets/data/{NEW}',(ROOT/'corpus_manifest.json').read_text())
