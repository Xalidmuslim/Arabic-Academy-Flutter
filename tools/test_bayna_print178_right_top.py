import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint178RightTop(unittest.TestCase):
    def test_plurals_and_existing_happiness_id(self):
        def read(name):
            return json.loads((Path('assets/data')/name).read_text())['entries']
        plurals=read('entries_bayna_print178_right_top_20261214.json')
        self.assertEqual([x['source_provenance']['cross_reference'] for x in plurals], ['سَطْرٌ', 'سَطْلٌ', 'سَاعٍ'])
        self.assertTrue(all(x['source_provenance']['pdf_page']==182 and not x['book_references'] for x in plurals))
        h=next(x for x in read('entries.json') if x['id']=='l1u14_015')
        self.assertEqual(h['source_provenance']['printed_page'],178)
        self.assertEqual([(x['book'],x['chapter'],x.get('printed_glossary_position')) for x in h['book_references']], [(1,14,None),(2,3,28)])
        self.assertIn('شَقَاءٌ',h['antonyms'])
        self.assertTrue(h['examples_ar'][0].endswith(normalize('NFC','فِي شَقَاءٍ.')))
