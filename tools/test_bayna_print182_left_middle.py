import json
import unittest
import unicodedata
from pathlib import Path


class Print182LeftMiddleTest(unittest.TestCase):
    def test_two_restored_adjectives_and_one_existing_adjective(self):
        D = Path('assets/data')
        f = 'entries_bayna_print182_left_middle_20261215.json'
        norm = lambda s: unicodedata.normalize('NFC', s)
        self.assertIn(f, (D/'corpus_manifest.json').read_text())
        a,b = json.loads((D/f).read_text())['entries']
        self.assertEqual(norm('سُمِّيٌّ'),a['arabic'])
        self.assertEqual(norm('سُمٌّ'),a['source_provenance']['cross_reference'])
        self.assertEqual(norm('سَمِيكٌ'),b['arabic'])
        self.assertEqual(norm('اُكْتُبِ اللَّوْحَةَ بِخَطٍّ سَمِيكٍ لِنَرَاهَا عَنْ بُعْدٍ.'),b['examples_ar'][0])
        c = next(r for r in json.loads((D/'entries.json').read_text())['entries'] if r['id']=='l1u5_023')
        self.assertEqual('12:43',c['source_provenance']['quran_reference'])
        self.assertEqual(norm('إِنِّي أَرَى سَبْعَ بَقَرَاتٍ سِمَانٍ يَأْكُلُهُنَّ سَبْعٌ عِجَافٌ'),c['examples_ar'][0])
