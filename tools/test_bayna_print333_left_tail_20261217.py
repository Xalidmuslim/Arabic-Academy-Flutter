import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
def norm(s): return u.normalize("NFC", s)

class Print333LeftTail(unittest.TestCase):
    def setUp(self):
        self.rows = {e['arabic']: e for e in json.loads((D / 'entries_bayna_print333_left_tail_20261217.json').read_text())['entries']}

    def test_new_heads_proverb_and_nonfinancial_gain(self):
        self.assertEqual(list(self.rows), ['مَكَرَ', 'مُكْرَهٌ', 'مَكْسَبٌ'])
        e = self.rows['مُكْرَهٌ']
        self.assertEqual(e['examples_ar'][2], 'مُكْرَهٌ أَخَاكَ لَا بَطَلٌ.')
        self.assertIn(norm('لُغَةِ الْقَصْرِ'), e['usage_note_ar'])
        self.assertIn('عِلْمٍ', self.rows['مَكْسَبٌ']['meaning_ar'])

    def test_full_quran_verses_and_hafs_variant(self):
        e = self.rows['مَكَرَ']
        self.assertEqual(e['source_provenance']['quran_reference'], '8:30')
        self.assertTrue(e['examples_ar'][1].endswith(norm('وَاللَّهُ خَيْرُ الْمَاكِرِينَ')))
        x = self.get('entries_level3_03_04.json', 'l3u04_027')
        self.assertEqual(x['source_provenance']['quran_reference'], '17:38')
        self.assertEqual(x['examples_ar'][1], norm('كُلُّ ذَلِكَ كَانَ سَيِّئُهُ عِنْدَ رَبِّكَ مَكْرُوهًا'))
        self.assertEqual(x['example_evidence'][1], 'printed_quran_full_verse')
        self.assertEqual(x['meaning_ar'], 'عَمَلٌ يُطْلَبُ تَرْكُهُ دُونَ إِلْزَامٍ.')
        self.assertEqual(len(x['additional_meanings_ar']), 2)

    def test_textbook_id_and_references_remain(self):
        e = self.get('entries_bayna_textbook_v3u15_20261208.json', 'bayna_textbook_v3u15_042')
        self.assertEqual(e['source_provenance']['printed_page'], 333)
        self.assertEqual(e['book_references'][0]['printed_glossary_position'], 42)
        self.assertEqual(e['example_evidence'], ['printed_source_example', 'editorial_example_i3rab_reviewed', 'editorial_example_i3rab_reviewed'])
        self.assertIn(norm('مُبْتَسِمٌ'), e['antonyms'][0])

    @staticmethod
    def get(file, ident):
        return next(e for e in json.loads((D / file).read_text())['entries'] if e['id'] == ident)
