import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print297_right_20261216.json'
L = 'entries_bayna_print297_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize("NFC", text)

SCAN = 'a2d98cbf6cd309bac2ac072e09679260b1fa20dec0af4cfa7ddf82d7fae2f995'

class Print297(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'مَأْتَمٌ مَأْثُورٌ مُؤَدَّبٌ مُؤَذِّنٌ'),
                                 (L, 'left', 'مِئْذَنَةٌ مَأْذُونٌ مَأْزِقٌ مَأْسَاةٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (297, 300, column))
            self.assertEqual(obj['original_scan_sha256'], SCAN)
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_readings_and_roles(self):
        x = card('entries_bayna_textbook_v4u08_20261211.json','bayna_textbook_v4u08_037')
        self.assertEqual(x['arabic'], n('مُؤَلَّفٌ'))
        author = card('entries_level3_05_06.json','l3u05_007')
        self.assertEqual(author['arabic'], n('مُؤَلِّفٌ'))
        self.assertNotEqual(author['id'], x['id'])
        familiar = card('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_147')
        self.assertEqual((familiar['source_provenance']['print_continuation_page'], familiar['source_provenance']['print_continuation_pdf_page']), (298, 301))
        call = card(R,'bayna_print297_right_20261216_1102')
        self.assertEqual(call['source_provenance']['quran_reference'], '12:70')
        self.assertEqual(call['example_evidence'][2:], ['printed_hadith_excerpt','printed_quran_excerpt'])
