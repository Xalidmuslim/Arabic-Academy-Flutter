import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==k)
def n(s): return u.normalize('NFC',s)
class Print355RightBottom(unittest.TestCase):
    def test_ratio_keeps_old_id_and_separates_percentage(self):
        a=row('entries_level4_draft_01_02.json','l4draft01_018')
        self.assertIn(n('إِلَى الْإِنَاثِ فِي الْمَدِينَةِ'),a['examples_ar'][1])
        self.assertIn(n('وَلَا تَكُونُ كُلُّ نِسْبَةٍ مِئَوِيَّةً'),a['usage_note_ar'])
        self.assertTrue(a['book_references'])
        self.assertEqual(a['source_provenance']['print_segment'],'bottom')
    def test_weave_keeps_both_witnessed_vowel_variants(self):
        b=row('entries_practical_textiles_20261025.json','editorial_textiles_20261025_068')
        self.assertIn(n('يَنْسِجُ'),b['grammar'][0])
        self.assertIn(n('يَنْسُجُ'),b['grammar'][0])
        self.assertIn(n('نَسَجَ عَلَى مِنْوَالِهِ.'),b['examples_ar'])
        self.assertIn(n('قَلَّدَ'),b['additional_meanings_ar'][0])
