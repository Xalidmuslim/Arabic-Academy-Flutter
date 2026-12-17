import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print341LeftTop(unittest.TestCase):
    def test_existing_office_and_accusative_remain(self):
        for f,i in [('entries_bayna_textbook_v4u12_20261212.json','bayna_textbook_v4u12_055'),('entries_nouns_education_20261025.json','ind_noun_education_20261025_131')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual((e['source_provenance']['print_column'],e['source_provenance']['printed_page']),('left',341))
            if i.startswith('bayna'):
                self.assertTrue(e['book_references'])
                self.assertTrue(e['examples_ar'][0].startswith(n('تَوَلَّى شُرَيْحٌ')))
            else:
                self.assertIn(n('حَدَّدَ الْمُدَرِّسُ الِاسْمَ الْمَنْصُوبَ.'),e['examples_ar'])
    def test_supported_and_table(self):
        r=rows('entries_bayna_print341_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مَنْصُورٌ','مِنْضَدَةٌ'])
        self.assertEqual(r[0]['examples_ar'][1],n('إِنَّهُ كَانَ مَنْصُورًا'))
        self.assertEqual(r[0]['example_evidence'][1],'printed_quran_excerpt')
        self.assertIn('طَاوِلَةٌ',r[1]['synonyms'])
