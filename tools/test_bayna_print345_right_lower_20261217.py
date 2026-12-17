import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print345RightLower(unittest.TestCase):
    def test_death_excerpt_and_nominal_links(self):
        a,b=rows('entries_bayna_print345_right_lower_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مَوْتَى','مَوْجٌ'))
        self.assertEqual(a['source_provenance']['cross_reference'],n('مَيِّتٌ'))
        self.assertEqual(b['source_provenance']['cross_reference'],'مَوْجَةٌ')
        r=next(x for x in rows('entries_bayna_textbook_v2u15_20261210.json') if x['id']=='bayna_textbook_v2u15_049')
        self.assertTrue(r['book_references'])
        self.assertEqual(r['examples_ar'][1],n('الَّذِي خَلَقَ الْمَوْتَ وَالْحَيَاةَ'))
        self.assertEqual(r['example_evidence'][1],'printed_quran_excerpt')

    def test_wave_does_not_confuse_radio_sound_and_water(self):
        for f,i in [('entries_advanced_astronomy_20261025.json','editorial_astronomy_20261025_037'),('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_045'),('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_047')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['source_provenance']['printed_page'],345)
            self.assertEqual(e['source_provenance']['quran_reference'],'10:22')
            self.assertEqual(e['examples_ar'][1],n('وَجَاءَهُمُ الْمَوْجُ مِنْ كُلِّ مَكَانٍ'))
            self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt_with_collective_form')
            self.assertIn(n('مَوْجَةَ الصَّوْتِ'),e['usage_note_ar'])
