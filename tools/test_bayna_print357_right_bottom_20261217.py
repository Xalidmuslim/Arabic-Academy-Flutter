import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print357RightBottom(unittest.TestCase):
    def test_half_and_share_keep_exact_verse_boundaries(self):
        a=next(e for e in rows('entries_bayna_textbook_v1u11_20261209.json') if e['id']=='bayna_textbook_v1u11_037')
        c=next(e for e in rows('entries_bayna_textbook_v3u10_20261210.json') if e['id']=='bayna_textbook_v3u10_049')
        self.assertEqual(a['examples_ar'][3],n('وَإِنْ كَانَتْ وَاحِدَةً فَلَهَا النِّصْفُ'))
        self.assertEqual(a['example_evidence'][3],'printed_quran_excerpt')
        self.assertTrue(c['examples_ar'][1].endswith(n('قَلَّ مِنْهُ أَوْ كَثُرَ نَصِيبًا مَفْرُوضًا')))
        self.assertEqual(c['source_provenance']['print_example_continues_in'],'left_column_top')
        self.assertEqual(c['example_evidence'][1],'printed_quran_full_verse_spanning_columns')
        self.assertTrue(a['book_references'] and c['book_references'])
    def test_sincerity_is_distinct_from_the_verse_beyond_its_excerpt(self):
        b,=rows('entries_bayna_print357_right_bottom_20261217.json')
        self.assertEqual(b['arabic'],n('نَصُوحٌ'))
        self.assertTrue(b['examples_ar'][0].endswith(n('تَوْبَةً نَصُوحًا')))
        self.assertEqual(b['example_evidence'],['printed_quran_excerpt'])
