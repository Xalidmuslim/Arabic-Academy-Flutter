import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"

def get(file, ident):
    return next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == ident)

class Print333RightTail(unittest.TestCase):
    def test_library_headword_and_two_printed_senses_in_all_legacy_ids(self):
        for file, ident in [('entries_level3_05_06.json','l3u05_014'),('entries.json','l1u7_015'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_021')]:
            e = get(file, ident)
            self.assertEqual(e['source_provenance']['print_segment'], 'tail')
            self.assertEqual(e['example_evidence'][:2], ['printed_source_example'] * 2)
            self.assertEqual(e['examples_ar'][:2], [u.normalize('NFC', s) for s in ['اشْتَرَيْتُ الْمُعْجَمَ مِنَ الْمَكْتَبَةِ الْكُبْرَى.','يُمَارِسُ الطُّلَّابُ الْقِرَاءَةَ فِي مَكْتَبَةِ الْجَامِعَةِ.']])
            self.assertFalse(e['antonyms'])

    def test_written_decreed_letter_remain_distinct(self):
        e = get('entries_adjectives_cognition_20261025.json', 'ind_adjective_cognition_20261025_034')
        self.assertEqual(e['source_provenance']['printed_page'], 333)
        self.assertIn('مَكَاتِيبُ', e['grammar'][0])
        self.assertEqual(e['example_evidence'], ['printed_source_example']*4 + ['editorial_example_i3rab_reviewed'])
        self.assertIn('رِسَالَةٌ تُقْرَأُ أَوْ تُرْسَلُ.', e['additional_meanings_ar'])
        self.assertTrue(all('طَرِيقَةِ' in a or 'سِيَاقِ' in a for a in e['antonyms']))
