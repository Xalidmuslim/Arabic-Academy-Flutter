import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
def get(f,i): return next(x for x in rows(f) if x['id']==i)

class Print346RightTop(unittest.TestCase):
    def test_topic_has_two_plurals_and_does_not_claim_hadith_card(self):
        x=get('entries_level3_05_06.json','l3u05_022')
        self.assertIn('مَوَاضِيعُ',x['grammar'][0])
        self.assertIn('مَوْضُوعَاتٌ',x['grammar'][0])
        self.assertEqual(x['source_provenance']['printed_page'],346)
        other=get('entries_level3_03_04.json','l3u04_011')
        self.assertFalse(other.get('source_provenance'))

    def test_objectivity_uses_adjectival_printed_examples(self):
        e=get('entries_level4_draft_01_02.json','l4draft01_022')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['example_evidence'][:2],['printed_example_of_adjectival_form']*2)
        self.assertIn(n('ذَاتِيَّةً'),e['examples_ar'][1])

    def test_homeland_verse_and_exact_role_forms(self):
        w=get('entries_level3_03_04.json','l3u03_006')
        self.assertEqual(w['source_provenance']['quran_reference'],'9:25')
        self.assertIn(n('لَقَدْ نَصَرَكُمُ اللَّهُ فِي مَوَاطِنَ كَثِيرَةٍ'),w['examples_ar'])
        e=get('entries.json','l1u13_002')
        self.assertIn(n('مُوَظِّفٍ'),e['usage_note_ar'])
        self.assertTrue(e['book_references'])
        self.assertEqual(e['source_provenance']['printed_page'],346)
