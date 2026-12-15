"""Printed word order, shape distinctions and separate source references."""
import json
import unicodedata
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets' / 'data'
n = lambda s: unicodedata.normalize('NFC', s)

def rows(name):
    return json.loads((D / name).read_text())['entries']

def get(name, key):
    return next(row for row in rows(name) if row['id'] == key)

class Print215RightTailTest(unittest.TestCase):
    def test_scoped_restorations_and_preserved_ids(self):
        chunk = 'entries_bayna_print215_right_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}', json.loads((D/'corpus_manifest.json').read_text())['files'])
        restored = rows(chunk)
        self.assertEqual([(r['id'], r['arabic']) for r in restored], [
            ('bayna_print215_20261215_249', n('طَرْدٌ')),
            ('bayna_print215_20261215_250', n('طُرْشٌ')),
            ('bayna_print215_20261215_251', n('طَرَفٌ')),
        ])
        verb = get('entries_bayna_textbook_v3u03_20261210.json', 'bayna_textbook_v3u03_027')
        fabric = get('entries_practical_textiles_20261025.json', 'editorial_textiles_20261025_047')
        funny = get('entries_bayna_textbook_v3u08_20261210.json', 'bayna_textbook_v3u08_038')
        self.assertEqual([r['arabic'] for r in (verb, fabric, funny)], list(map(n, ['طَرَدَ','طَرَّزَ','طُرَفٌ'])))
        for row in [*restored, verb, fabric, funny]:
            p = row['source_provenance']
            self.assertEqual((p['printed_page'], p['pdf_page'], p['print_column']), (215, 219, 'right'))
            self.assertEqual(len(row['examples_ar']), len(row['example_evidence']))
        self.assertEqual(verb['book_references'][0]['printed_glossary_position'], 27)
        self.assertEqual(funny['book_references'][0]['printed_glossary_position'], 38)
        self.assertEqual(verb['source_provenance']['quran_reference'], '6:52')
        self.assertTrue(verb['examples_ar'][0].endswith(n('يُرِيدُونَ وَجْهَهُ﴾')))
        edge = restored[-1]
        self.assertEqual(edge['source_provenance']['example_continuation_column'], 'left')
        self.assertEqual(edge['source_provenance']['quran_reference'], '13:41')
        self.assertTrue(edge['examples_ar'][2].endswith(n('وَهُوَ سَرِيعُ الْحِسَابِ﴾')))
        self.assertEqual(get('entries_bayna_textbook_v3u13_20261210.json',
                             'bayna_textbook_v3u13_042')['arabic'], n('طَرْفٌ'))
