import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print348LeftTop(unittest.TestCase):
    def test_paired_headword_with_masculine_intensifier(self):
        r=rows('entries_bayna_print348_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n('نَابِغٌ'),n('نَابِغَةٌ'),n('نَابِهٌ')])
        self.assertEqual(r[0]['source_provenance']['printed_parallel_headword'],n('نَابِغَةٌ'))
        self.assertIn(n('لِلْمُبَالَغَةِ'),r[1]['usage_note_ar'])
        self.assertEqual(r[1]['examples_ar'][0],n('كَانَ ابْنُ حَزْمٍ الْأَنْدَلُسِيُّ نَابِغَةً فِي عَصْرِهِ.'))
        self.assertIn(n('مَغْمُورٌ'),r[2]['antonyms'][0])
    def test_existing_natij_keeps_both_roles(self):
        a=next(x for x in rows('entries_bayna_textbook_v3u07_20261210.json') if x['id']=='bayna_textbook_v3u07_037')
        self.assertEqual(a['source_provenance']['printed_page'],348)
        self.assertEqual(a['examples_ar'][2],n('مَا نَاتِجُ جَمْعِ ٧ وَ٩؟'))
        self.assertTrue(any(x.startswith(n('هَذَا التَّأَخُّرُ')) for x in a['examples_ar']))
