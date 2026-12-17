import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print343LeftTop(unittest.TestCase):
    def test_new_heads_and_distinct_senses(self):
        r=rows('entries_bayna_print343_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مَهْزَلَةٌ','مَهْلَكَةٌ','مُهَلْهَلٌ'])
        self.assertTrue(all(x['source_provenance']['print_column']=='left' for x in r))
        self.assertIn(n('غَيْرَ مُنَقَّحٍ'),r[2]['additional_meanings_ar'][0])
        self.assertEqual(len(r[2]['examples_ar']),2)

    def test_important_and_conditional_preserve_school_references(self):
        a=next(x for x in rows('entries_adjectives_context_20261025.json') if x['id']=='ind_adjective_context_20261025_153')
        self.assertTrue(a['book_references'])
        self.assertIn(n('حِفْظُ الصِّحَّةِ أَمْرٌ مُهِمٌّ.'),a['examples_ar'])
        self.assertEqual(a['source_provenance']['printed_page'],343)
        e=next(x for x in rows('entries_bayna_textbook_v3u07_20261210.json') if x['id']=='bayna_textbook_v3u07_036')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['source_provenance']['text_status'],'printed_examples_verified_temporal_analysis_disputed')
        self.assertEqual(e['example_evidence'],['printed_source_example']*2+['editorial_example_i3rab_reviewed'])
        self.assertIn(n('مَتَى تَزُرْنِي أُكْرِمْكَ'),e['usage_note_ar'])
