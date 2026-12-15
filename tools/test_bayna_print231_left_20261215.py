import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT = 'entries_bayna_print231_left_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, id):
    return next(e for e in read(name)['entries'] if e['id'] == id)


class Print231Left(unittest.TestCase):
    def test_heads_provenance(self):
        manifest = read('corpus_manifest.json')
        self.assertIn(PRINT, json.dumps(manifest, ensure_ascii=False))
        batch = read(PRINT)
        self.assertEqual((batch['printed_page'], batch['pdf_page'], batch['print_column']), (231, 236, 'left'))
        self.assertEqual([x['arabic'] for x in batch['entries']], list(map(n, [
            'عَرْقَلَ','عُرْقُوبٌ','عَرَكَ','عَرَمْرَمٌ','عُرُوشٌ','عُرُوقٌ',
            'عَرِيَ','عَرِيقٌ','عَرِينٌ','عَزَّ','عَزَا'])))
        self.assertEqual(batch['entries'][-1]['source_provenance']['continued_printed_page'], 232)
        for word in ('عُرُوشٌ', 'عُرُوقٌ'):
            rec = next(x for x in batch['entries'] if x['arabic'] == n(word))
            self.assertEqual(rec['source_provenance']['evidence_scope'], 'standalone_plural_cross_reference')

    def test_examples_and_old_ids(self):
        rec = next(e for e in read(PRINT)['entries'] if e['arabic'] == n('عَرِيَ'))
        self.assertEqual(rec['examples_ar'][1], n('إِنَّ لَكَ أَلَّا تَجُوعَ فِيهَا وَلَا تَعْرَى'))
        self.assertEqual(rec['example_evidence'][1], 'printed_quran_full_verse')
        wide = card('entries_bayna_textbook_v4u03_20261211.json','bayna_textbook_v4u03_044')
        self.assertEqual(wide['examples_ar'][1], n('وَإِذَا مَسَّهُ الشَّرُّ فَذُو دُعَاءٍ عَرِيضٍ'))
        self.assertEqual(wide['example_evidence'][1], 'printed_quran_excerpt')
        self.assertEqual(wide['book_reference']['printed_glossary_position'], 44)
        married = card('entries.json','l2u03_007')
        self.assertIn(n('الرَّجُلِ وَالْمَرْأَةِ'), ' '.join(married['additional_meanings_ar']))
        self.assertEqual(married['book_reference']['index'], 7)
