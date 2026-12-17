import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print356LeftBottom(unittest.TestCase):
    def test_explicit_verb_differs_from_noun_and_advice_cross_reference(self):
        a,b=rows('entries_bayna_print356_left_bottom_20261217.json')
        self.assertEqual([a['arabic'],b['arabic']],list(map(n,['نَصَّ','نَصَائِحُ'])))
        self.assertIn(n('عَلَى أَهَمِّيَّةِ'),a['examples_ar'][0])
        self.assertEqual(b['source_provenance']['cross_reference'],n('نَصِيحَةٌ'))
        for f,k in [('entries_level4_draft_05_06.json','l4draft06_004'),('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_014')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(e['arabic'],n('نَصٌّ'))
            self.assertIn(n('نَصَّ الْحَدِيثِ'),e['examples_ar'][0])
    def test_active_keeps_printed_contrast_and_existing_ids(self):
        for f,k in [('entries.json','l1u6_028'),('entries_adjectives_character_20261025.json','ind_adjective_character_20261025_017')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertIn(n('كَسُولٌ'),e['antonyms'])
            self.assertIn(n('النُّشَطَاءِ'),e['examples_ar'][0])
            self.assertIn(n('الْكَسْرَةُ'),e['usage_note_ar'])
