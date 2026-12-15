import json
import unicodedata
import unittest
from pathlib import Path

DATA=Path(__file__).resolve().parents[1]/'assets'/'data'
PRINT_R='entries_bayna_print239_right_20261215.json'
PRINT_L='entries_bayna_print239_left_20261215.json'


def n(s):
    return unicodedata.normalize('NFC',s)


def read(name):
    return json.loads((DATA/name).read_text())


def card(name,id):
    return next(e for e in read(name)['entries'] if e['id']==id)


class Print239(unittest.TestCase):
    def test_exact_print_sequences(self):
        manifest=json.dumps(read('corpus_manifest.json'),ensure_ascii=False)
        for file,col,heads in [
            (PRINT_R,'right',['عَنِتَ','عَنْجَهِيَّةٌ','عَنَدَ','عَنْزٌ','عَنَسَ','عُنُسٌ','عُنْصُرِيَّةٌ']),
            (PRINT_L,'left',['عُنُقٌ','عَنْكَبُوتٌ','عَنْوَةً'])
        ]:
            self.assertIn(file,manifest)
            batch=read(file)
            self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_column']),(239,244,col))
            self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,heads)))
        racism=read(PRINT_R)['entries'][-1]
        self.assertEqual(racism['example_evidence'][0],'printed_hadith_rewording_not_exact_primary_text')
        self.assertIn(n('أَحْمَرَ'),racism['usage_note_ar'])

    def test_distinct_print_scopes(self):
        spider=read(PRINT_L)['entries'][1]
        self.assertIn(n('الْعَنْكَبِيَّاتِ'),spider['meaning_ar'])
        self.assertIn(n('لَا مِنَ الْحَشَرَاتِ'),spider['usage_note_ar'])
        self.assertEqual(spider['examples_ar'][1],n('وَإِنَّ أَوْهَنَ الْبُيُوتِ لَبَيْتُ الْعَنْكَبُوتِ'))
        verb=card('entries_bayna_textbook_v4u05_20261211.json','bayna_textbook_v4u05_034')
        self.assertEqual(verb['source_provenance']['continued_printed_page'],240)
        self.assertTrue(verb['examples_ar'][1].endswith(n('بِالْبَيِّنَاتِ وَبِالَّذِي قُلْتُمْ')))
        elem=card('entries_bayna_textbook_v3u14_20261207.json','bayna_textbook_v3u14_054')
        self.assertIn(n('أُسْرَةٍ لُغَوِيَّةٍ'),elem['usage_note_ar'])
