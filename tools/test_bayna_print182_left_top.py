import json
import unittest
import unicodedata
from pathlib import Path


class Print182LeftTopTest(unittest.TestCase):
    def test_existing_two_entries_and_one_restored_headword(self):
        D = Path('assets/data')
        f = 'entries_bayna_print182_left_top_20261215.json'
        norm = lambda s: unicodedata.normalize('NFC', s)
        self.assertIn(f, (D/'corpus_manifest.json').read_text())
        fish, = json.loads((D/f).read_text())['entries']
        self.assertEqual(norm('سَمَكَةٌ'),fish['arabic'])
        self.assertEqual(norm('سَمَكٌ'),fish['source_provenance']['cross_reference'])
        def row(file, id):
            return next(x for x in json.loads((D/file).read_text())['entries'] if x['id']==id)
        p = row('entries_bayna_textbook_v3u15_20261208.json','bayna_textbook_v3u15_011')
        self.assertEqual(norm('سُمٌّ'),p['source_provenance']['cross_reference'])
        n = row('entries_bayna_textbook_v3u05_20261210.json','bayna_textbook_v3u05_020')
        self.assertEqual('53:27',n['source_provenance']['quran_reference'])
        self.assertEqual(norm('إِنَّ الَّذِينَ لَا يُؤْمِنُونَ بِالْآخِرَةِ لَيُسَمُّونَ الْمَلَائِكَةَ تَسْمِيَةَ الْأُنْثَى'),n['examples_ar'][1])
