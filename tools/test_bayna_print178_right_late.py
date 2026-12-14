import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint178RightLate(unittest.TestCase):
    def test_existing_entries_and_scan_attribution(self):
        def read(name):
            return {e['id']:e for e in json.loads((Path('assets/data')/name).read_text())['entries']}
        verb=read('entries_level2_11_12.json')['l2u12_027']
        self.assertEqual(verb['source_provenance']['printed_sense_count'],2)
        self.assertEqual(verb['source_provenance']['quran_references'],['20:15','53:39'])
        self.assertEqual(verb['examples_ar'][2],normalize('NFC','وَأَنْ لَيْسَ لِلْإِنْسَانِ إِلَّا مَا سَعَى'))
        self.assertEqual(verb['book_references'][1]['printed_glossary_position'],29)
        legacy=read('entries.json')
        self.assertEqual(legacy['l1u14_005']['source_provenance']['cross_reference'],'سَعَى')
        self.assertTrue(all(x=='editorial_example_i3rab_reviewed' for x in legacy['l1u14_005']['example_evidence']))
        self.assertEqual(legacy['l1u2_005']['source_provenance']['quran_reference'],'11:105')
        self.assertEqual(legacy['l1u2_005']['examples_ar'][1],normalize('NFC','يَوْمَ يَأْتِ لَا تَكَلَّمُ نَفْسٌ إِلَّا بِإِذْنِهِ فَمِنْهُمْ شَقِيٌّ وَسَعِيدٌ'))
        self.assertEqual(legacy['l1u2_005']['book_references'][1]['printed_glossary_position'],21)
