import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint179RightMiddle(unittest.TestCase):
    def test_diptote_exact_verse_and_three_senses(self):
        d=Path('assets/data')
        s,r=json.loads((d/'entries_bayna_print179_right_middle_20261214.json').read_text())['entries']
        self.assertEqual((s['arabic'],s['source_provenance']['printed_headword']),('سَقَرُ','سَقَرٌ'))
        self.assertEqual(s['examples_ar'][1],normalize('NFC','ذُوقُوا مَسَّ سَقَرَ'))
        self.assertEqual(s['source_provenance']['quran_reference'],'54:48')
        self.assertIn(normalize('NFC','«اسْمُ» فَاعِلٌ مُضَافٌ'),s['usage_note_ar'])
        self.assertEqual(r['examples_ar'][1],normalize('NFC','حُدِّدَ سَقْفُ الْإِنْتَاجِ فِي الْمَصْنَعِ بِأَلْفِ وَحْدَةٍ يَوْمِيًّا.'))
        self.assertNotIn('quran_reference',r['source_provenance'])
        v=next(x for x in json.loads((d/'entries_verbs_home_20261025.json').read_text())['entries'] if x['id']=='editorial_verbs_home_20261025_084')
        self.assertEqual(v['source_provenance']['printed_sense_count'],3)
        self.assertEqual(v['book_references'][0]['printed_glossary_position'],26)
