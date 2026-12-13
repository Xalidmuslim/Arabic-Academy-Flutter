import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
NEW='entries_bayna_print158_right_lower_20261214.json'

def n(s):
    return normalize('NFC',s)

class BaynaPrint158RightLowerTest(unittest.TestCase):
    def setUp(self):
        self.verb,self.noun,self.kick=json.loads((ROOT/NEW).read_text())['entries']

    def test_shared_heading_keeps_verb_and_noun_as_distinct_grammatical_cards(self):
        self.assertEqual(self.verb['arabic'],'رَفْرَفَ')
        self.assertEqual(self.noun['arabic'],'رَفْرَفٌ')
        self.assertEqual(self.verb['source_provenance']['printed_headword'],self.noun['source_provenance']['printed_headword'])
        self.assertTrue(self.verb['examples_ar'][0].endswith('الْمَبْنَى.'))
        self.assertEqual(self.noun['source_provenance']['quran_reference'],'55:76')
        self.assertNotIn('quran_reference',self.verb['source_provenance'])
        self.assertIn(f'assets/data/{NEW}',(ROOT/'corpus_manifest.json').read_text())

    def test_new_kick_card_and_existing_reject_card_retain_vocalization(self):
        self.assertEqual(self.kick['source_provenance']['printed_present'],'يَرْفُسُ')
        self.assertIn('يَرْفِسُ',self.kick['grammar'][0])
        rows=json.loads((ROOT/'entries_verbs_learning_20261025.json').read_text())['entries']
        d=next(x for x in rows if x['id']=='editorial_verbs_learning_20261025_030')
        self.assertEqual(d['book_references'][0]['printed_glossary_position'],31)
        self.assertEqual(d['source_provenance']['printed_masdars'],['رَفْضًا'])
        self.assertIn(n('أَنْ يَأْكُلَ طَعَامَهُ'),d['examples_ar'][0])
