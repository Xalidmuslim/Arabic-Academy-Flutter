import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']

class Print334LeftMid(unittest.TestCase):
    def test_fill_verb_exact_printed_quran_excerpt(self):
        e = next(e for e in read('entries_verbs_home_20261025.json') if e['id']=='editorial_verbs_home_20261025_045')
        self.assertEqual(e['source_provenance']['quran_reference'],'7:18')
        self.assertEqual(e['examples_ar'][3],norm('لَأَمْلَأَنَّ جَهَنَّمَ مِنْكُمْ أَجْمَعِينَ'))
        self.assertEqual(e['example_evidence'],['printed_source_example']*3+['printed_quran_excerpt','editorial_example_i3rab_reviewed'])

    def test_printed_tanwin_and_both_feminines(self):
        e = read('entries_bayna_print334_left_mid_20261217.json')[0]
        self.assertEqual(e['arabic'],'مَلْآنٌ')
        self.assertIn('مَلْآنَةٌ',e['grammar'][0])
        self.assertIn('مَلْأَى',e['grammar'][0])
        self.assertEqual(e['examples_ar'],['الْكُوبُ مَلْآنٌ بِالْعَصِيرِ.'])
        self.assertEqual(e['antonyms'],['فَارِغٌ'])

    def test_sheet_is_not_the_feminine_of_full(self):
        e = read('entries_bayna_print334_left_mid_20261217.json')[1]
        self.assertEqual(e['arabic'],'مُلَاءَةٌ')
        self.assertEqual(e['example_evidence'],['printed_source_example']*2)
        self.assertIn(norm('مَلْآنَةٌ'),e['usage_note_ar'])
