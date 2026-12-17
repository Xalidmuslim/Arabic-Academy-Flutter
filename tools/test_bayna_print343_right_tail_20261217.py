import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print343RightTail(unittest.TestCase):
    def test_existing_dowry_and_polite_ids_remain(self):
        e=next(x for x in rows('entries.json') if x['id']=='l2u03_009')
        self.assertEqual(e['arabic'],'مَهْرٌ')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['source_provenance']['unconfirmed_printed_attribution'],n('خَيْرُهُنَّ أَقَلُّهُنَّ مُهُورًا'))
        self.assertTrue(all('خَيْرُهُنَّ' not in x for x in e['examples_ar']))
        a=next(x for x in rows('entries_adjectives_character_20261025.json') if x['id']=='ind_adjective_character_20261025_066')
        self.assertEqual(a['source_provenance']['printed_page'],343)
        self.assertIn(n('شَكَرَ الضَّيْفُ الطِّفْلَ الْمُهَذَّبَ.'),a['examples_ar'])
    def test_distinct_foal_mortar_festival(self):
        r=rows('entries_bayna_print343_right_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مُهْرٌ','مِهْرَاسٌ','مَهْرَجَانٌ'])
        self.assertIn('مِهْرَجَانٌ',r[2]['grammar'][0])
