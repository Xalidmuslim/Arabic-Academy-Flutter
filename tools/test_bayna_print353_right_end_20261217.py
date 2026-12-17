import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print353RightEnd(unittest.TestCase):
    def test_detached_pronoun_editorial_correction(self):
        a=next(x for x in rows('entries_bayna_textbook_v2u04_20261210.json') if x['id']=='bayna_textbook_v2u04_052')
        self.assertIn(n('مُنْفَصِلٌ'),a['grammar'][0]); self.assertEqual(a['source_provenance']['printed_grammar_label'],'ضمير رفع متصل')
        self.assertEqual(a['example_evidence'][4],'printed_quran_excerpt')
    def test_nahr_form_and_nahw_senses(self):
        a,=rows('entries_bayna_print353_right_end_20261217.json')
        self.assertEqual(a['source_provenance']['quran_reference'],'108:2')
        self.assertIn(n('يَنْحَرُ'),a['grammar'][0])
        b=next(x for x in rows('entries_level2_07_08.json') if x['id']=='l2u07_007')
        self.assertGreaterEqual(len(b['additional_meanings_ar']),3)
        self.assertIn(n('نَحْوَ أُسْبُوعٍ'),b['examples_ar'][2])
