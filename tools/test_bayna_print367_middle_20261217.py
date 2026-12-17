import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
def rows(name):
    return json.loads((ROOT/name).read_text())['entries']

class Print367Middle(unittest.TestCase):
    def test_headwords_and_distinct_readings(self):
        names=[r['arabic'] for r in rows('entries_bayna_print367_right_middle_20261217.json')]
        self.assertEqual(names,['هَجَا','هِجَاءٌ','هَجَدَ'])
        h=rows('entries_bayna_print367_right_middle_20261217.json')[-1]
        self.assertEqual(h['example_evidence'][1],'printed_quran_excerpt_derived_verb')
        self.assertEqual(h['source_provenance']['quran_reference'],'17:79')

    def test_hjr_keeps_textbook_id_and_preserves_quote_boundaries(self):
        h=next(r for r in rows('entries_bayna_textbook_v2u07_20261210.json') if r['id']=='bayna_textbook_v2u07_053')
        self.assertEqual(h['source_provenance']['printed_page'],367)
        self.assertEqual(len(h['examples_ar']),5)
        self.assertEqual(h['examples_ar'][0],normalize('NFC','هَجَرَتْ أَصْحَابَ الْبَاطِلِ.'))
        self.assertEqual(h['examples_ar'][2],normalize('NFC','لَا يَحِلُّ لِمُسْلِمٍ أَنْ يَهْجُرَ أَخَاهُ فَوْقَ ثَلَاثٍ'))
        self.assertEqual(h['example_evidence'][2],'printed_hadith_excerpt')
        self.assertEqual(h['book_reference']['source_type'],'print_textbook_index_position')
