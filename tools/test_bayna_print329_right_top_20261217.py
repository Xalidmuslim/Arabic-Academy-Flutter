import json
import unittest
import unicodedata
from pathlib import Path
D = Path('assets/data')
F = 'entries_bayna_print329_right_top_20261217.json'
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print329RightTop(unittest.TestCase):
    def test_washing_place_and_device_are_distinct(self):
        machine, faint = read(F)
        place = find('entries_level2_09_10.json','l2u10_008')
        self.assertEqual((place['arabic'],machine['arabic']),('مَغْسَلَةٌ','مِغْسَلَةٌ'))
        self.assertEqual(machine['source_provenance']['single_printed_entry_variant'],'vocalized_second_sense_in_shared_print_entry')
        self.assertEqual(faint['arabic'],unicodedata.normalize('NFC','مَغْشِيٌّ عَلَيْهِ'))
        self.assertIn('مُغْمًى عَلَيْهِ',faint['synonyms'])
        self.assertTrue(place['book_references'])
    def test_pride_and_colic_vocalizations_retained_on_same_ids(self):
        g=find('entries_adjectives_character_20261025.json','ind_adjective_character_20261025_078')
        self.assertEqual(g['arabic'],'مَغْرُورٌ')
        x=find('entries.json','l1u15_018')
        self.assertEqual(x['arabic'],'مَغْصٌ')
        self.assertEqual(x['source_provenance']['printed_headword'],'مَغَصٌ')
        self.assertIn('الْمَغَصِ',x['examples_ar'][0])
