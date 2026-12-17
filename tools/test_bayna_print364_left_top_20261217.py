import json
from pathlib import Path
import unittest
from unicodedata import normalize

DATA = Path(__file__).resolve().parents[1] / 'assets/data'


def n(s):
    return normalize('NFC', s)


def cards(file):
    return json.loads((DATA / file).read_text())['entries']


class Print364LeftTop(unittest.TestCase):
    def test_sleep_references_are_not_printed_examples(self):
        for f, key in [('entries_level3_07_08.json','l3u07_001'),
                       ('entries_nouns_health_20261025.json','ind_noun_health_20261025_135'),
                       ('entries_level3_01_02.json','l3u02_019')]:
            x = next(x for x in cards(f) if x['id']==key)
            self.assertEqual(x['source_provenance']['cross_reference'], n('نَامَ'))
            self.assertEqual(x['source_provenance']['printed_page'], 364)
            self.assertTrue(all(v=='editorial_example_i3rab_reviewed' for v in x['example_evidence']))
            self.assertIn(n('يَقَظَةٌ'),x['antonyms'])

    def test_nun_letter_and_fish_stay_in_one_printed_article(self):
        rows = cards('entries_bayna_print364_left_top_20261217.json')
        self.assertEqual(len(rows),1)
        x=rows[0]
        self.assertEqual(x['arabic'],n('نُونٌ'))
        self.assertTrue(x['additional_meanings_ar'][0].startswith(n('الْحُوتُ')))
        self.assertEqual(x['source_provenance']['quran_reference'],'21:87')
        self.assertEqual(x['example_evidence'],['printed_quran_full_verse','editorial_example_i3rab_reviewed'])
        self.assertTrue(x['examples_ar'][0].startswith(n('وَذَا النُّونِ')))
