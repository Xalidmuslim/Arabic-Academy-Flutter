import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print276_right_20261215.json'
L = 'entries_bayna_print276_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)




class Print276(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَنَتَ قَنَصَ قَنَطَ قِنْطَارٌ قَنْطَرَةٌ قَنِعَ قُنُوتٌ قَهَّارٌ قَهَرَ قَهْقَهَ'), (L, 'left', 'قُوَّادٌ قَوَارِبُ قَوَافِلُ قَوَانِينُ قُوتٌ قَوْسٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (276, 281, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_conjugation_and_two_quran_boundaries(self):
        a = card(R, 'bayna_print276_right_20261215_895')
        self.assertEqual(a['source_provenance']['source_form_status'], 'printed_double_fatha_historically_attested')
        self.assertEqual(a['visual_verification']['source_form_status'], a['source_provenance']['source_form_status'])
        self.assertIn('قَنَطَ يَقْنَطُ', a['source_provenance']['print_conjugation_note'])
        for variant in ('قَنِطَ يَقْنَطُ', 'قَنَطَ يَقْنِطُ', 'قَنَطَ يَقْنُطُ'):
            self.assertIn(variant, ' '.join(a['grammar']))
        self.assertIn('تَدَاخُلِ', a['source_provenance']['print_conjugation_note'])
        self.assertIn('https://books.rafed.net/view/2068/page/376', a['sources'])
        self.assertIn('https://ablibrary.net/book_content/b/5407/295?lang=ar', a['sources'])
        self.assertEqual(a['examples_ar'][1], 'لَا تَقْنَطُوا مِنْ رَحْمَةِ اللَّهِ إِنَّ اللَّهَ يَغْفِرُ الذُّنُوبَ جَمِيعًا')
        self.assertEqual(a['source_provenance']['quran_reference'], '39:53')
        b = card(R, 'bayna_print276_right_20261215_896')
        self.assertEqual(b['source_provenance']['quran_reference'], '4:20')
        self.assertEqual(b['source_provenance']['secondary_quran_reference'], '3:14')
        self.assertEqual(b['example_evidence'][1:3], ['printed_quran_full_verse','printed_quran_excerpt'])
