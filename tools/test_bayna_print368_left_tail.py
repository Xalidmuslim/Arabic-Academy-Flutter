import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'

class Print368LeftTail(unittest.TestCase):
    def test_pour_printed_masdar_is_not_represented_as_confirmed_norm(self):
        chatter, pouring = json.loads((D/'entries_bayna_print368_left_tail_20261217.json').read_text())['entries']
        self.assertIn('يَهْرِفُ', chatter['grammar'][0])
        self.assertIn('هَرْقًا',pouring['grammar'][0])
        self.assertEqual(pouring['source_provenance']['printed_masdar_conflict'],'هَرَقًا')
        self.assertEqual(pouring['visual_verification']['status'],'printed_derivative_discrepancy_requires_review')

    def test_pyramid_sense_ends_on_next_page_but_lesson_still_means_old_age(self):
        data = json.loads((D/'entries_bayna_textbook_v3u04_20261210.json').read_text())['entries']
        x = next(e for e in data if e['id']=='bayna_textbook_v3u04_047')
        p = x['source_provenance']
        self.assertEqual((p['printed_page'],p['pdf_page'],p['continuation_printed_page'],p['continuation_pdf_page']), (368,371,369,372))
        self.assertEqual(p['textbook_reference_scope'],'advanced_age_only')
        self.assertEqual(x['book_references'][0]['printed_glossary_position'],47)
        self.assertIn(normalize('NFC','بِنَاءٌ حَجَرِيٌّ'),x['additional_meanings_ar'][0])
        self.assertEqual(x['examples_ar'][2],normalize('NFC','يَزُورُ السُّيَّاحُ أَهْرَامَ مِصْرَ.'))
