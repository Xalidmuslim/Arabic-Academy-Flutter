import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print354LeftBottom(unittest.TestCase):
    def test_new_heads_meaning_and_verb_governance(self):
        a,b=rows('entries_bayna_print354_left_bottom_20261217.json')
        self.assertEqual([a['arabic'],b['arabic']],list(map(n,['نَزْلَةٌ','نَزَّهَ'])))
        self.assertEqual(a['examples_ar'],[n('تَنْتَشِرُ نَزَلَاتُ الْبَرْدِ فِي فَصْلِ الشِّتَاءِ.')])
        self.assertIn(n('النَّزْلَةِ الْمَعَوِيَّةِ'),a['usage_note_ar'])
        self.assertIn(n('«عَنْ»'),b['grammar'][0])
        self.assertIn(n('عَنِ الْأَخْلَاقِ الدَّنِيئَةِ'),b['examples_ar'][0])
    def test_outing_keeps_both_ids_and_old_link(self):
        for f,k in [('entries.json','l2u02_006'),('entries_nouns_sports_recreation_20261026.json','editorial_sports_20261026_190')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(e['source_provenance']['print_segment'],'bottom')
            self.assertEqual(e['example_evidence'][:2],['printed_source_example']*2)
            self.assertIn(n('إِلَى الْجِبَالِ كُلَّ أُسْبُوعٍ'),e['examples_ar'][1])
            if f=='entries.json': self.assertTrue(e['book_references'])
