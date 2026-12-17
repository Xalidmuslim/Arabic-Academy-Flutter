import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print343LeftTail(unittest.TestCase):
    def test_existing_task_and_printed_caption_pairs(self):
        r=next(x for x in rows('entries_nouns_time_planning_20261026.json') if x['id']=='editorial_time_20261026_053')
        self.assertEqual(r['arabic'],n('مُهِمَّةٌ'))
        self.assertEqual(r['source_provenance']['old_editorial_headword'],n('مَهَمَّةٌ'))
        self.assertIn(n('أَكْمَلَتِ الطَّالِبَةُ مُهِمَّتَهَا فِي الْوَقْتِ.'),r['examples_ar'])
        for f,i,a in (
                ('entries_adjectives_character_20261025.json','ind_adjective_character_20261025_020','مُجِدٌّ'),
                ('entries_bayna_textbook_v2u13_20261210.json','bayna_textbook_v2u13_044','فَرِحٌ')):
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['source_provenance']['printed_image_caption_contrast'][1],n(a))
            self.assertTrue(any(x.startswith(n(a)) for x in e['antonyms']))

    def test_voicelessness_and_profession_cross_reference(self):
        a,b=rows('entries_bayna_print343_left_tail_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مَهْمُوسٌ','مِهَنٌ'))
        self.assertEqual(a['antonyms'],['مَجْهُورٌ'])
        self.assertIn(n('الْوَتَرَانِ الصَّوْتِيَّانِ'),a['meaning_ar'])
        self.assertIn('سِيبَوَيْهِ',a['usage_note_ar'])
        self.assertEqual(b['source_provenance']['cross_reference'],'مِهْنَةٌ')
