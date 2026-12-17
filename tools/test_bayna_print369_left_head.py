import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']

class Print369LeftHead(unittest.TestCase):
    def test_defeat_preserves_id_but_no_longer_includes_draw(self):
        x=next(a for a in rows('entries_nouns_sports_recreation_20261026.json') if a['id']=='editorial_sports_20261026_018')
        self.assertEqual(x['source_provenance']['print_column'],'left')
        self.assertIn('خَسَارَةٌ',x['meaning_ar'])
        self.assertNotIn(normalize('NFC','عَدَمُ تَحْقِيقِ الْفَوْزِ'),x['meaning_ar'])
        self.assertEqual(x['additional_meanings_ar'],[])
        self.assertEqual(x['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])

    def test_three_distinct_present_vowels_and_quran_excerpt(self):
        thin,whisper,palm=rows('entries_bayna_print369_left_head_20261217.json')
        self.assertIn('هَزْلَى',thin['grammar'][0])
        self.assertEqual([x['arabic'] for x in (whisper,palm)],list(map(lambda x:normalize('NFC',x),('هَسَّ','هَشَّ'))))
        self.assertEqual(palm['source_provenance']['present_forms_by_printed_sense'],[normalize('NFC', x) for x in ('يَهُشُّ','يَهَشُّ','يَهِشُّ')])
        self.assertEqual(palm['source_provenance']['quran_reference'],'20:18')
        self.assertEqual(palm['examples_ar'][1],normalize('NFC','وَأَهُشُّ بِهَا عَلَى غَنَمِي'))
