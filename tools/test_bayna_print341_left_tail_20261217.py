import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print341LeftTail(unittest.TestCase):
    def test_region_variants_keep_one_existing_article_and_binding(self):
        e=next(x for x in rows('entries_level2_13_14.json') if x['id']=='l2u13_004')
        self.assertEqual(e['arabic'],'مِنْطَقَةٌ')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['source_provenance']['printed_headword'],'مَنْطِقَةٌ')
        self.assertTrue(e['examples_ar'][0].startswith(n('بَيْتِي قَرِيبٌ مِنَ الْمَنْطِقَةِ')))
        self.assertTrue(any('khzanah.com' in s for s in e['sources']))
    def test_four_more_articles_keep_printed_meanings(self):
        self.assertEqual(rows('entries_bayna_print341_left_tail_20261217.json')[0]['arabic'],'مَنْظَرٌ')
        r=next(x for x in rows('entries_adjectives_cognition_20261025.json') if x['id']=='ind_adjective_cognition_20261025_035')
        self.assertIn('مَكْتُوبٌ',' '.join(r['antonyms']))
        for f,i in [('entries_practical_textiles_20261025.json','editorial_textiles_20261025_101'),('entries_bayna_textbook_v3u14_20261207.json','bayna_textbook_v3u14_071')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertTrue(e['book_references'])
            self.assertEqual(e['source_provenance']['printed_page'],341)
            self.assertEqual(e['example_evidence'][0],'printed_source_example')
