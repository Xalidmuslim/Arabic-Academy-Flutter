import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT = 'entries_bayna_print232_right_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


class Print232Right(unittest.TestCase):
    def setUp(self):
        self.batch = read(PRINT)
        self.rows = {e['arabic']: e for e in self.batch['entries']}

    def test_exact_printed_sequence_and_forms(self):
        self.assertIn(PRINT, json.dumps(read('corpus_manifest.json'), ensure_ascii=False))
        self.assertEqual((self.batch['printed_page'], self.batch['pdf_page'], self.batch['print_column']), (232, 237, 'right'))
        self.assertEqual(list(self.rows), list(map(n, [
            'عَزَاءٌ','عَزَّزَ','عَزَلَ','عَزَمَ','عَزَّى','عَزِيزٌ',
            'عَسَّ','عَسَاكِرُ','عَسُرَ','عُسْرَةٌ','عَسْعَسَ'])))
        self.assertIn(n('ع ز ي'), self.rows[n('عَزَّى')]['grammar'][0])
        self.assertIn(n('يَعْسُرُ'), self.rows[n('عَسُرَ')]['grammar'][0])
        self.assertEqual(self.rows[n('عَسَاكِرُ')]['source_provenance']['evidence_scope'], 'standalone_plural_cross_reference')

    def test_quote_boundaries_and_continuation(self):
        for word, example, typ, idx in [
            ('عَزَّزَ','إِذْ أَرْسَلْنَا إِلَيْهِمُ اثْنَيْنِ فَكَذَّبُوهُمَا فَعَزَّزْنَا بِثَالِثٍ','printed_quran_excerpt',1),
            ('عَزَمَ','وَإِنْ عَزَمُوا الطَّلَاقَ فَإِنَّ اللَّهَ سَمِيعٌ عَلِيمٌ','printed_quran_full_verse',0),
            ('عُسْرَةٌ','وَإِنْ كَانَ ذُو عُسْرَةٍ فَنَظِرَةٌ إِلَى مَيْسَرَةٍ','printed_quran_excerpt',1),
            ('عَسْعَسَ','وَاللَّيْلِ إِذَا عَسْعَسَ','printed_quran_full_verse',1),
        ]:
            rec = self.rows[n(word)]
            self.assertEqual(rec['examples_ar'][idx], n(example))
            self.assertEqual(rec['example_evidence'][idx], typ)
        rec = self.rows[n('عَسْعَسَ')]
        self.assertEqual(rec['source_provenance']['continued_print_column'], 'left')
        self.assertIn(n('أَدْبَرَ'), ' '.join(rec['additional_meanings_ar']))
