import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT = 'entries_bayna_print236_right_top_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, id):
    return next(e for e in read(name)['entries'] if e['id'] == id)


class Print236RightTop(unittest.TestCase):
    def test_exact_printed_sequence(self):
        batch = read(PRINT)
        self.assertIn(PRINT,json.dumps(read('corpus_manifest.json'),ensure_ascii=False))
        self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_segment']),(236,241,'right_top'))
        self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,['عَكَسَ','عَكْسٌ','عَكَفَ','عَلَا'])))
        self.assertEqual(batch['entries'][2]['examples_ar'][1],n('فَأَتَوْا عَلَى قَوْمٍ يَعْكُفُونَ عَلَى أَصْنَامٍ'))
        self.assertEqual(batch['entries'][3]['examples_ar'][1],n('إِنَّ فِرْعَوْنَ عَلَا فِي الْأَرْضِ'))

    def test_old_stable_ids_and_examples(self):
        for f,id in [('entries.json','l2u01_008'),('entries_nouns_health_20261025.json','ind_noun_health_20261025_094')]:
            e=card(f,id)
            self.assertEqual(e['arabic'],n('عِلَاجٌ'))
            self.assertEqual(e['examples_ar'][:2],list(map(n,['وَصَفَ لِي الطَّبِيبُ عِلَاجًا نَافِعًا.','هَذِهِ مُشْكِلَةٌ لَا عِلَاجَ لَهَا.'])))
        for f,id in [('entries.json','l2u03_012'),('entries_nouns_education_20261025.json','ind_noun_education_20261025_097')]:
            e=card(f,id)
            self.assertEqual(e['arabic'],n('عَلَاقَةٌ'))
            self.assertIn(n('عَلَائِقُ'),e['grammar'][0])
