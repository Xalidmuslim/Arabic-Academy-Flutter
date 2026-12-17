import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
def get(f,i): return next(x for x in rows(f) if x['id']==i)

class Print346RightTail(unittest.TestCase):
    def test_location_exact_full_verse_and_old_sense_remains(self):
        for f,i in [('entries_level2_13_14.json','l2u13_002'),('entries_level4_draft_07_08.json','l4draft08_006')]:
            e=get(f,i)
            self.assertEqual(e['examples_ar'][2],n('فَلَا أُقْسِمُ بِمَوَاقِعِ النُّجُومِ'))
            self.assertEqual(e['example_evidence'][2],'printed_quran_full_verse')
            self.assertEqual(e['source_provenance']['quran_reference'],'56:75')
            self.assertIn('مَوْقِعَةٌ',e['usage_note_ar'])

    def test_prescribed_time_is_not_the_entire_verse(self):
        a,=rows('entries_bayna_print346_right_tail_20261217.json')
        self.assertEqual(a['arabic'],'مَوْقُوتٌ')
        self.assertEqual(a['examples_ar'],[n('إِنَّ الصَّلَاةَ كَانَتْ عَلَى الْمُؤْمِنِينَ كِتَابًا مَوْقُوتًا')])
        self.assertEqual(a['source_provenance']['quran_reference'],'4:103')
        self.assertEqual(a['example_evidence'],['printed_quran_excerpt'])
