import json
import unittest
import unicodedata
from pathlib import Path


class Print182RightTopTest(unittest.TestCase):
    def test_existing_two_entries_and_two_restored_headwords(self):
        D = Path('assets/data')
        norm = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print182_right_top_20261215.json'
        self.assertIn(f, (D/'corpus_manifest.json').read_text())
        rows = json.loads((D/f).read_text())['entries']
        self.assertEqual([r['arabic'] for r in rows], [norm('سَمَرَ'), norm('سِمْسِمٌ')])
        self.assertIn(norm('لَا تَسْمُرْ كَثِيرًا فِي اللَّيْلِ، وَنَمْ مُبَكِّرًا.'), rows[0]['examples_ar'])
        self.assertIn(norm('بُذُورُ'), rows[1]['additional_meanings_ar'][0])
        def row(file, id):
            return next(x for x in json.loads((D/file).read_text())['entries'] if x['id'] == id)
        h = row('entries_bayna_textbook_v4u07_20261211.json','bayna_textbook_v4u07_016')
        self.assertEqual(h['source_provenance']['pdf_page'],186)
        self.assertIn(norm('لَوْنُ السَّيَّارَةِ سَمَاوِيٌّ.'),h['examples_ar'])
        p = row('entries.json','l1u9_014')
        self.assertIn(norm('سَمَحْتُ لَهُ أَنْ يَذْهَبَ مَعَ أَصْدِقَائِهِ.'),p['examples_ar'])
