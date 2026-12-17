import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'
F = 'entries_bayna_print371_left_head_20261217.json'

def n(s):
    return normalize('NFC', s)

def rows(f):
    return json.loads((D / f).read_text())['entries']

def entry(f,k):
    return next(e for e in rows(f) if e['id']==k)

class Print371LeftHead(unittest.TestCase):
    def test_existing_ids_and_printed_examples(self):
        for f,k,s in [
            ('entries_level2_07_08.json','l2u08_025','هَنَّأَ النَّاجِحُونَ بَعْضُهُمْ بَعْضًا.'),
            ('entries_bayna_textbook_v1u9_20261209.json','bayna_textbook_v1u9_038','اِجْلِسْ هُنَا بِقُرْبِ النَّافِذَةِ.'),
            ('entries.json','l1u11_028','يَقِفُ الطُّلَّابُ هُنَاكَ أَمَامَ الْمَدْرَسَةِ.'),
        ]:
            x=entry(f,k)
            self.assertIn(n(s),list(map(n,x['examples_ar'])))
            self.assertTrue(x['book_references'])
            self.assertEqual(x['source_provenance']['print_column'],'left')

    def test_two_independent_headings_and_cross_reference(self):
        p,s=rows(F)
        self.assertEqual([p['arabic'],s['arabic']],list(map(n,['هَنَاتٌ','هَنَةٌ'])))
        self.assertEqual(p['source_provenance']['cross_reference'],n('هَنَةٌ'))
        self.assertEqual(s['examples_ar'][0],n('مَا أَكْثَرَ الْهَنَاتِ فِي هَذَا الزَّمَانِ!'))
        self.assertEqual(s['example_evidence'][0],'printed_source_example')

    def test_textbook_and_editorial_senses_kept_separate(self):
        here=entry('entries_bayna_textbook_v1u9_20261209.json','bayna_textbook_v1u9_038')
        there=entry('entries.json','l1u11_028')
        self.assertEqual(here['book_reference']['printed_glossary_page'],475)
        self.assertIn('هُنَالِكَ',' '.join(there['synonyms']))
        self.assertTrue(any('وُجُود' in s for s in there['additional_meanings_ar']))
