import json
import unicodedata
import unittest
from pathlib import Path


class Print190RightTest(unittest.TestCase):
    def test_sail_arteries_and_three_quran_passages(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print190_right_top_20261215.json'
        self.assertIn(f'assets/data/{f}', json.loads((data / 'corpus_manifest.json').read_text())['files'])
        arteries, flee = json.loads((data / f).read_text())['entries']
        self.assertEqual(arteries['arabic'], n('شَرَايِينُ'))
        self.assertEqual(arteries['source_provenance']['cross_reference'], n('شِرْيَانٌ'))
        self.assertEqual(flee['source_provenance']['quran_reference'], '8:57')
        self.assertIn(n('فَشَرِّدْ'), flee['examples_ar'][1])
        self.assertEqual(flee['example_evidence'][1], 'printed_quran_full_verse_related_derived_form')
        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)
        sail = row('entries_nouns_transport_20261025.json', 'ind_noun_transport_20261026_125')
        self.assertEqual(sail['arabic'], n('شِرَاعٌ'))
        self.assertEqual(sail['source_provenance']['printed_page'], 190)
        drink = row('entries.json', 'l1u5_031')
        self.assertEqual(drink['examples_ar'][1], n('عَيْنًا يَشْرَبُ بِهَا عِبَادُ اللَّهِ يُفَجِّرُونَهَا تَفْجِيرًا'))
        self.assertEqual(row('entries.json', 'l2u05_034')['examples_ar'][1], n('قَالَ رَبِّ اشْرَحْ لِي صَدْرِي'))
        condition = row('entries_nouns_commerce_20261025.json', 'ind_noun_commerce_20261026_075')
        self.assertEqual([r['chapter'] for r in condition['book_references']], [6, 8])
        self.assertEqual(condition['source_provenance']['pdf_page'], 194)
