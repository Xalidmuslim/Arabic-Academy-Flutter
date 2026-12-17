import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print344LeftTop(unittest.TestCase):
    def test_occupation_and_engineer_sources(self):
        for f,i in [
            ('entries.json','l1u8_008'),
            ('entries_daily_society_20261025.json','editorial_daily_society_20261025_028'),
            ('entries_nouns_community_20261025.json','ind_noun_community_20261026_042'),
            ('entries.json','level1_topic1_016'),
        ]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['source_provenance']['printed_page'],344)
            self.assertEqual(e['source_provenance']['print_column'],'left')
            self.assertEqual(e['example_evidence'][:2],['printed_source_example']*2)
        e=next(x for x in rows('entries.json') if x['id']=='l1u8_008')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['source_provenance']['related_printed_cross_reference_page'],343)

    def test_dowry_reference_and_two_precise_verse_excerpts(self):
        a,b=rows('entries_bayna_print344_left_top_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مُهُورٌ','مُهَيْمِنٌ'))
        self.assertEqual(a['source_provenance']['cross_reference'],'مَهْرٌ')
        self.assertEqual(b['source_provenance']['quran_references'],['59:23','5:48'])
        self.assertEqual(b['examples_ar'][0],n('الْمُهَيْمِنُ الْعَزِيزُ الْجَبَّارُ الْمُتَكَبِّرُ'))
        self.assertEqual(b['examples_ar'][2],n('مُصَدِّقًا لِمَا بَيْنَ يَدَيْهِ مِنَ الْكِتَابِ وَمُهَيْمِنًا عَلَيْهِ'))
