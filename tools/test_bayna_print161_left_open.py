import json
from pathlib import Path
import unittest

D = Path('assets/data')


class BaynaPrint161LeftOpenTest(unittest.TestCase):
    def test_existing_textbook_verb_preserves_link_and_printed_senses(self):
        e = next(e for e in json.loads((D / 'entries.json').read_text())['entries']
                 if e['id'] == 'l1u14_021')
        self.assertEqual(e['arabic'], 'رَمَى')
        self.assertEqual(e['book_references'][0]['printed_glossary_position'], 24)
        p = e['source_provenance']
        self.assertEqual((p['printed_page'], p['pdf_page']), (161, 165))
        self.assertEqual(p['printed_masdars'], ['رَمْيًا', 'رِمَايَةً'])
        self.assertEqual(p['quran_reference'], ['8:17', '24:4'])
        self.assertEqual(e['example_evidence'][:2], ['printed_quran_excerpt'] * 2)
        self.assertEqual(len(e['examples_ar']), len(e['example_evidence']))

    def test_masdar_has_own_card_and_cross_reference(self):
        fname = 'entries_bayna_print161_left_open_20261214.json'
        e, = json.loads((D / fname).read_text())['entries']
        self.assertEqual((e['id'], e['arabic']), ('bayna_print161_20261214_010', 'رَمْيٌ'))
        self.assertEqual(e['source_provenance']['cross_reference'], 'رَمَى')
        self.assertEqual(e['book_references'], [])
        self.assertIn(fname, (D / 'corpus_manifest.json').read_text())
