import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT = 'entries_bayna_print234_right_top_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, id):
    return next(e for e in read(name)['entries'] if e['id'] == id)


class Print234RightTop(unittest.TestCase):
    def test_heads_provenance(self):
        batch = read(PRINT)
        self.assertIn(PRINT,json.dumps(read('corpus_manifest.json'),ensure_ascii=False))
        self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_segment']),(234,239,'right_top'))
        self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,['عُضْوِيَّةٌ','عَطِبَ'])))
        self.assertIn(n('صَلَحَ'),batch['entries'][1]['antonyms'])

    def test_exact_printed_quotes_and_stable_ids(self):
        donation = card('entries_bayna_textbook_v2u12_20261210.json','bayna_textbook_v2u12_035')
        self.assertEqual(donation['examples_ar'][1],n('وَمَا كَانَ عَطَاءُ رَبِّكَ مَحْظُورًا'))
        self.assertEqual(donation['example_evidence'][1],'printed_quran_excerpt')
        sneeze = card('entries_verbs_home_20261025.json','editorial_verbs_home_20261025_027')
        self.assertEqual(sneeze['examples_ar'][0],n('إِذَا عَطَسَ أَحَدُكُمْ فَحَمِدَ اللَّهَ فَشَمِّتُوهُ'))
        self.assertEqual(sneeze['example_evidence'][0],'printed_hadith_excerpt')
        self.assertIn('https://sunnah.com/muslim:2992',sneeze['sources'])
