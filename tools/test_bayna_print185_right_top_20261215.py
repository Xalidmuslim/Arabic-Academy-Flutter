import json
import unittest
import unicodedata
from pathlib import Path


class Print185RightTopTest(unittest.TestCase):
    def test_exact_headwords_and_citation_boundaries(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print185_right_top_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        rows = json.loads((d/f).read_text())['entries']
        self.assertEqual([r['arabic'] for r in rows], list(map(n, ['سِوَى', 'سَوِيٌّ', 'سَيِّئَةٌ'])))
        self.assertTrue(all(r['source_provenance']['printed_page'] == 185 for r in rows))
        self.assertEqual(rows[1]['source_provenance']['quran_reference'], '67:22')
        self.assertEqual(rows[1]['examples_ar'][0], n('أَفَمَنْ يَمْشِي مُكِبًّا عَلَى وَجْهِهِ أَهْدَى أَمَّنْ يَمْشِي سَوِيًّا عَلَى صِرَاطٍ مُسْتَقِيمٍ'))
        self.assertEqual(rows[2]['source_provenance']['quran_reference'], '3:120')
        self.assertTrue(rows[2]['examples_ar'][0].endswith(n('يَفْرَحُوا بِهَا')))
        self.assertIn(n('الشِّدَّةِ'), rows[2]['additional_meanings_ar'][0])
