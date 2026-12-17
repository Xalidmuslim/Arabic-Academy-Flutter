import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print342LeftTop(unittest.TestCase):
    def test_existing_mina_unchanged_id_and_case_reading(self):
        e=next(x for x in rows('entries.json') if x['id']=='l1u14_010')
        self.assertEqual(e['arabic'],'مِنًى')
        self.assertEqual(e['source_provenance']['print_column'],'left')
        self.assertIn(n('يَبِيتُ الْحُجَّاجُ بِمِنًى.'),e['examples_ar'])
    def test_restorations_and_printed_verse(self):
        a,b,c,d=rows('entries_bayna_print342_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c,d)],[n(x) for x in ('مَنْهَلٌ','مُنَوَّعٌ','مَنِيَّةٌ','مُنِيرٌ')])
        self.assertEqual(d['examples_ar'][1],n('وَجَعَلَ فِيهَا سِرَاجًا وَقَمَرًا مُنِيرًا'))
        self.assertEqual(d['example_evidence'][1],'printed_quran_excerpt')
