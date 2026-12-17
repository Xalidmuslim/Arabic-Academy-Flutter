import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'

def n(s):
    return u.normalize('NFC', s)

def rows(f):
    return json.loads((D / f).read_text())['entries']

def one(f, k):
    return next(x for x in rows(f) if x['id'] == k)

class Print360LeftTop(unittest.TestCase):
    def test_precious_plural_and_veil_not_verbatim_hadith(self):
        a,b = rows('entries_bayna_print360_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b)], list(map(n, ['نَفِيسٌ','نِقَابٌ'])))
        self.assertIn(n('نَفِيسَةٌ'), a['grammar'][0])
        self.assertEqual(a['source_provenance']['printed_plural_as_seen'], n('نَفَائِسُ'))
        self.assertIn(n('نُقُبٌ'), b['grammar'][0])
        self.assertEqual(b['example_evidence'][0],'printed_source_example_hadith_paraphrase')

    def test_existing_ids_and_examples(self):
        for f,i in [('entries_nouns_community_20261025.json','ind_noun_community_20261026_045'),('entries_nouns_community_20261025.json','ind_noun_community_20261026_095'),('entries_level4_draft_01_02.json','l4draft02_015')]:
            a = one(f,i)
            self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['print_column']),(360,'left'))
            self.assertEqual(a['example_evidence'][0],'printed_source_example')
            self.assertTrue(len(a['examples_ar']) > 1)
