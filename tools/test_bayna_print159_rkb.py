import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(s):
    return normalize('NFC',s)
class BaynaPrint159RkbTest(unittest.TestCase):
    def test_three_similar_heads_keep_distinct_forms_and_stable_ids(self):
        a=get('entries_practical_crafts_20261025.json','editorial_crafts_20261025_049')
        b=get('entries_bayna_textbook_v4u11_20261211.json','bayna_textbook_v4u11_024')
        c=get('entries.json','l1u6_016')
        self.assertEqual(list(map(lambda e:n(e['arabic']), (a,b,c))),list(map(n,['رَكَّبَ','رَكْبٌ','رَكِبَ'])))
        self.assertTrue(all(x['source_provenance']['printed_page']==159 for x in (a,b,c)))
        self.assertEqual(b['book_reference']['printed_glossary_position'],24)
        self.assertFalse(c['book_reference']['official_end_glossary_checked'])
        self.assertIn('أَرْكَبَ',a['grammar'][1])

    def test_quran_and_hadith_are_limited_to_the_printed_examples(self):
        b=get('entries_bayna_textbook_v4u11_20261211.json','bayna_textbook_v4u11_024')
        c=get('entries.json','l1u6_016')
        self.assertEqual(b['example_evidence'][0],'printed_source_hadith_checked_against_collection')
        self.assertEqual(c['source_provenance']['quran_reference'],'16:8')
        self.assertTrue(c['examples_ar'][0].endswith('وَزِينَةً'))
        self.assertNotIn('وَيَخْلُقُ',c['examples_ar'][0])
