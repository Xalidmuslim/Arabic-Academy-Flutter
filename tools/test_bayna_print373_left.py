import json
import unittest
from pathlib import Path
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'
F = 'entries_bayna_print373_left_20261217.json'

def get(file, identity):
    return next(row for row in json.loads((D / file).read_bytes())['entries'] if row['id'] == identity)

class Print373Left(unittest.TestCase):
    def test_stable_nouns_and_printed_evidence(self):
        valley = get('entries_nouns_environment_20261025.json', 'ind_noun_environment_20261026_056')
        imports = get('entries_level2_09_10.json', 'l2u09_022')
        for row in (valley, imports):
            src = row['source_provenance']
            self.assertEqual((src['printed_page'], src['pdf_page'], src['print_column']), (373, 376, 'left'))
            self.assertEqual(len(row['examples_ar']), len(row['example_evidence']))
        self.assertEqual(valley['source_provenance']['printed_plurals'], [normalize('NFC', x) for x in ('أَوْدِيَةٌ', 'وِدْيَانٌ')])
        self.assertEqual(valley['source_provenance']['quran_reference'], '14:37')
        self.assertIn('صَادِرَاتٌ', imports['antonyms'][0])
        self.assertTrue(imports['book_references'])

    def test_restored_verbs_and_attributed_examples(self):
        corpus = json.loads((D / F).read_bytes())['entries']
        self.assertEqual([e['arabic'] for e in corpus], ['وَارَى', 'وَازَرَ', 'وَازَى'])
        self.assertEqual(corpus[0]['source_provenance']['quran_reference'], '5:31')
        self.assertEqual(corpus[0]['example_evidence'][1], 'printed_quran_excerpt')
        self.assertEqual(corpus[1]['source_provenance']['printed_masdar'], 'مُوَازَرَةٌ')
        self.assertFalse(corpus[1]['source_provenance']['variant_attributed_to_print'])
        self.assertEqual(corpus[2]['examples_ar'][1], normalize('NFC', 'هَذَانِ الْمُسْتَقِيمَانِ مُتَوَازِيَانِ.'))
        manifest = json.loads((D / 'corpus_manifest.json').read_bytes())['files']
        self.assertEqual(manifest.count(f'assets/data/{F}'), 1)
