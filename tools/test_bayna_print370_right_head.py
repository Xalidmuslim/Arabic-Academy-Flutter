import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def entry(f,k): return next(e for e in rows(f) if e['id']==k)
def new(): return rows('entries_bayna_print370_right_head_20261217.json')

class Print370RightHead(unittest.TestCase):
    def test_existing_plateau_id_keeps_norm_and_records_print(self):
        h=entry('entries_advanced_ecology_20261025_b.json','editorial_earth_20261025_b_018')
        self.assertEqual(h['arabic'],'هَضْبَةٌ')
        self.assertEqual(h['source_provenance']['printed_headword'],'هَضَبَةٌ')
        self.assertEqual(h['visual_verification']['status'],'printed_vocalization_conflict_requires_review')
        self.assertEqual(entry('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_057')['arabic'],'هَضْبَةٌ')

    def test_root_specific_vowels_and_senses(self):
        digestion,rain,scatter,slip=new()
        self.assertEqual([x['arabic'] for x in new()],['هَضَمَ','هُطُولٌ','هَفَتَ','هَفْوَةٌ'])
        self.assertIn('يَهْضِمُ',digestion['grammar'][0])
        self.assertIn('حُقُوقَ',digestion['examples_ar'][1])
        self.assertEqual(scatter['source_provenance']['printed_masdar_conflict'],'هَفَاتًا')
        self.assertIn('هُفَاتًا',scatter['grammar'][0])
        self.assertEqual(scatter['visual_verification']['status'],'printed_derivative_discrepancy_requires_review')
        self.assertEqual(slip['examples_ar'][0],normalize('NFC','هَفَا الشَّابُّ هَفْوَةً ثُمَّ تَابَ.'))

    def test_textbook_id_and_sense_remain_separate_from_print(self):
        e=entry('entries_bayna_textbook_v4u04_20261211.json','bayna_textbook_v4u04_051')
        self.assertEqual(e['book_references'][0]['printed_glossary_position'],51)
        self.assertIn('وَاشْتَاقَ',e['meaning_ar'])
        self.assertEqual(e['examples_ar'][0],normalize('NFC','هَفَا الطِّفْلُ إِلَى أُمِّهِ، عِنْدَمَا سَمِعَ نِدَاءَهَا.'))
        self.assertEqual(e['example_evidence'].count('printed_source_example'),2)
