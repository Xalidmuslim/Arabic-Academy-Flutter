import json
from pathlib import Path
import unittest
from unicodedata import normalize

DATA = Path(__file__).resolve().parents[1] / 'assets/data'


def n(s):
    return normalize('NFC', s)


def cards(file):
    return json.loads((DATA / file).read_text())['entries']


class Print364RightTail(unittest.TestCase):
    def test_four_missing_headwords_and_no_false_attribution(self):
        items = cards('entries_bayna_print364_right_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in items],
                         list(map(n, ['نَوَاقِصُ','نَوَاهٍ','نُوحٌ','نَوْطٌ'])))
        self.assertEqual(items[0]['source_provenance']['cross_reference'], n('نَاقِصٌ'))
        self.assertIn(n('أَوَامِرُ'), items[1]['antonyms'])
        self.assertEqual(items[2]['source_provenance']['quran_reference'], '4:163')
        self.assertTrue(items[2]['examples_ar'][0].endswith(n('مِنْ بَعْدِهِ')))
        self.assertTrue(all(not x['book_references'] for x in items))

    def test_light_keeps_existing_id_and_distinct_printed_examples(self):
        x = next(x for x in cards('entries_semantic_disambiguation_20261025.json')
                 if x['id'] == 'semantic_polysemy_20261025_035')
        self.assertTrue(x['book_references'])
        self.assertEqual(x['source_provenance']['printed_page'], 364)
        self.assertEqual(x['source_provenance']['quran_reference'], '2:17')
        self.assertIn('printed_quran_full_verse', x['example_evidence'])
        self.assertTrue(any('ظَلَامٌ' in s for s in x['antonyms']))
