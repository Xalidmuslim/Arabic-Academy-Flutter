import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print345LeftTop(unittest.TestCase):
    def test_lonely_and_deposited_forms(self):
        a,b=rows('entries_bayna_print345_left_top_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مُوحِشٌ','مُودَعٌ'))
        self.assertEqual(a['source_provenance']['printed_image_caption_contrast'][1],'مُؤْنِسٌ')
        self.assertIn('الْمُودِعُ',b['usage_note_ar'])
        self.assertIn('فِي الْمَصْرِفِ.',b['examples_ar'][0])

    def test_uniform_and_affection_preserve_existing_cards(self):
        a=next(x for x in rows('entries_bayna_textbook_v3u09_20261210.json') if x['id']=='bayna_textbook_v3u09_049')
        self.assertTrue(a['book_references'])
        self.assertEqual(a['source_provenance']['printed_image_caption_contrast'][1],'مُخْتَلِفٌ')
        for f,i in [('entries.json','l2u03_013'),('entries_level3_11_12.json','l3u12_021')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['source_provenance']['print_column'],'left')
            self.assertEqual(e['source_provenance']['quran_reference'],'30:21')
            self.assertEqual(e['examples_ar'][1],n('وَجَعَلَ بَيْنَكُمْ مَوَدَّةً وَرَحْمَةً'))
            self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')
