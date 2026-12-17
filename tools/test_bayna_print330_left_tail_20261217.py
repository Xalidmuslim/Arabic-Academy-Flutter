import json
import unittest
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print330LeftTail(unittest.TestCase):
    def test_station_and_named_site_are_distinct(self):
        a=find('entries.json','l1u14_009')
        b=find('entries_bayna_textbook_v1u14_20261209.json','bayna_textbook_v1u14_051')
        self.assertEqual(a['arabic'],'مَقَامٌ')
        self.assertEqual(b['arabic'],'مَقَامُ إِبْرَاهِيمَ')
        self.assertEqual(a['example_evidence'][:2],['printed_source_example']*2)
        self.assertEqual(b['source_provenance']['quran_reference'],'2:125')
        self.assertEqual(b['example_evidence'][1],'printed_quran_excerpt')
        self.assertTrue(b['book_references'])
    def test_it_is_a_contract_and_both_ids_are_present(self):
        for p,k in [('entries_nouns_commerce_20261025.json','ind_noun_commerce_20261026_151'),('entries_practical_crafts_20261025.json','editorial_crafts_20261025_038')]:
            a=find(p,k)
            self.assertEqual(a['arabic'],'مُقَاوَلَةٌ')
            self.assertEqual(a['example_evidence'][:2],['printed_source_example']*2)
