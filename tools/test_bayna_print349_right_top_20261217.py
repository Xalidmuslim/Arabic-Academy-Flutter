import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,i):
    a=json.loads((D/f).read_text())
    return next(x for x in (a['entries'] if isinstance(a,dict) else a) if x['id']==i)
def n(s): return u.normalize('NFC',s)
class Print349RightTop(unittest.TestCase):
    def test_rarity_and_anecdote_distinct(self):
        for f,i in [('entries_level3_11_12.json','l3u11_015'),('entries_adjectives_cognition_20261025.json','ind_adjective_cognition_20261025_091')]:
            a=row(f,i)
            self.assertEqual(a['source_provenance']['printed_page'],349)
            self.assertTrue(a['examples_ar'][0].startswith(n('هَذَا إِنْسَانٌ نَادِرُ الْمِثَالِ')))
        b=row('entries_level3_07_08.json','l3u08_001')
        self.assertIn(n('نَوَادِرُ'),b['grammar'][0])
        self.assertIn(n('رَوَى الْجَدُّ نَادِرَةً طَرِيفَةً.'),b['examples_ar'])
    def test_full_and_partial_quran_examples_separate(self):
        cases=[
            ('entries_bayna_print349_right_top_20261217.json','bayna_print349_right_top_20261217_1586','26:157','فَعَقَرُوهَا فَأَصْبَحُوا نَادِمِينَ','printed_quran_full_verse'),
            ('entries_bayna_textbook_v2u02_20261209.json','bayna_textbook_v2u02_054','11:45','وَنَادَى نُوحٌ رَبَّهُ','printed_quran_excerpt'),
            ('entries_level2_11_12.json','l2u11_019','66:6','قُوا أَنْفُسَكُمْ وَأَهْلِيكُمْ نَارًا','printed_quran_excerpt')]
        for f,i,ref,ex,kind in cases:
            a=row(f,i)
            self.assertEqual(a['source_provenance']['quran_reference'],ref)
            self.assertEqual(a['examples_ar'][2],n(ex))
            self.assertEqual(a['example_evidence'][2],kind)
