import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
def rows(f): return json.loads((D/f).read_text())['entries']
def one(f,k): return next(x for x in rows(f) if x['id']==k)
class Print362LeftTop(unittest.TestCase):
 def test_new_heads_and_picture_distinction(self):
    a,b,c=rows('entries_bayna_print362_left_top_20261217.json')
    self.assertEqual([x['arabic'] for x in (a,b,c)],list(map(n,['نَمَّامٌ','نَمِرٌ','نَمَارِقُ'])))
    self.assertIn(n('الْبَبْرِ الْمُخَطَّطِ'),b['usage_note_ar'])
    self.assertIn(n('مُخَطَّطٍ'),b['source_provenance']['print_illustration_note_ar'])
    self.assertEqual(c['source_provenance']['quran_reference'],'88:15')
    self.assertEqual(c['example_evidence'],['printed_quran_full_verse'])
 def test_old_headwords_and_links(self):
    a=one('entries_bayna_textbook_v3u11_20261210.json','bayna_textbook_v3u11_054')
    self.assertEqual(a['source_provenance']['cross_reference'],n('نَمُوذَجٌ'))
    self.assertTrue(a['book_references'])
    b=one('entries_practical_textiles_20261025.json','editorial_textiles_20261025_046')
    self.assertEqual(b['source_provenance']['printed_page'],362)
    self.assertEqual(b['example_evidence'][:3],['printed_source_example']*3)
    self.assertTrue(b['book_references'])
