from pathlib import Path
import json
import unittest
from unicodedata import normalize

D=Path(__file__).resolve().parents[1]/'assets/data'
F='entries_bayna_print371_left_mid_20261217.json'
def n(s): return normalize('NFC',s)
def rows(f): return json.loads((D/f).read_bytes())['entries']
def entry(f,k):return next(r for r in rows(f) if r['id']==k)

class Print371LeftMid(unittest.TestCase):
    def test_two_restorations_and_printed_imperative(self):
        appearance,interval=rows(F)
        self.assertEqual([appearance['arabic'],interval['arabic']],list(map(n,['هِنْدَامٌ','هُنَيْهَةٌ'])))
        self.assertEqual(interval['examples_ar'][0],n('اُمْكُثْ هُنَا هُنَيْهَةً، ثُمَّ انْصَرِفْ.'))
        self.assertIn(n('هُنَيَّةٌ'),interval['synonyms'])

    def test_preserves_active_ids_and_textbook_refs(self):
        for f,k in [('entries.json','l1u8_015'),('entries.json','level1_topic1_050'),
                    ('entries_bayna_textbook_v1u11_20261209.json','bayna_textbook_v1u11_041')]:
            e=entry(f,k)
            self.assertTrue(e['book_references'])
            p=e['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_segment']),(371,374,'left_mid'))

    def test_geometry_air_and_pronoun_evidence(self):
        geo=entry('entries.json','l1u8_015')
        self.assertIn(n('أَخِي طَالِبٌ فِي كُلِّيَّةِ الْهَنْدَسَةِ.'),geo['examples_ar'])
        self.assertIn(n('الْخُطُوطِ'),''.join(geo['additional_meanings_ar']))
        air=entry('entries_bayna_textbook_v1u11_20261209.json','bayna_textbook_v1u11_041')
        self.assertEqual(air['source_provenance']['printed_plural'],n('أَهْوِيَةٌ'))
        self.assertNotIn(n('أَهْوَاءٌ'),''.join(air['grammar']))
        p=entry('entries.json','level1_topic1_050')
        self.assertEqual(p['examples_ar'][0],n('هُوَ الَّذِي خَلَقَ لَكُمْ مَا فِي الْأَرْضِ جَمِيعًا'))
        self.assertEqual(p['example_evidence'][0],'printed_quran_excerpt')
