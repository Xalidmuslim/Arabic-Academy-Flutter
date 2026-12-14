import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
NEW='entries_bayna_print158_left_lower_20261214.json'

def n(s):
    return normalize('NFC',s)

class BaynaPrint158LeftLowerTest(unittest.TestCase):
    def test_two_plurals_and_printed_masdar_preserve_vocalization(self):
        a,b,c=json.loads((ROOT/NEW).read_text())['entries']
        self.assertEqual((a['arabic'],b['arabic'],c['arabic']),('رِقَابٌ','رِقَاعٌ','رَقَبَ'))
        self.assertEqual((a['source_provenance']['cross_reference'],b['source_provenance']['cross_reference']),('رَقَبَةٌ','رُقْعَةٌ'))
        self.assertEqual(c['source_provenance']['printed_masdars'],['رَقْبًا','رِقَابَةً'])
        self.assertIn('رَقَابَةً',c['grammar'][0])
        self.assertEqual(c['examples_ar'][1],n('وَلَمْ تَرْقُبْ قَوْلِي'))

    def test_existing_neck_card_retains_textbook_and_two_verse_boundary(self):
        e=next(x for x in json.loads((ROOT/'entries_bayna_textbook_v3u11_20261210.json').read_text())['entries'] if x['id']=='bayna_textbook_v3u11_024')
        self.assertEqual(e['book_references'][0]['printed_glossary_position'],24)
        self.assertNotIn('pdf_lesson_page',e['book_references'][0])
        self.assertEqual(e['source_provenance']['quran_reference'],'90:12–13')
        self.assertEqual(e['examples_ar'][2],n('وَمَا أَدْرَاكَ مَا الْعَقَبَةُ ۝ فَكُّ رَقَبَةٍ'))
        self.assertEqual(e['example_evidence'][2],'printed_source_quran_excerpt_independently_verified')
