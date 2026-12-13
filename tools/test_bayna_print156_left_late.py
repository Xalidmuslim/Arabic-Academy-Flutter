import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(x):
    return normalize('NFC',x)

class BaynaPrint156LeftLateTest(unittest.TestCase):
    def test_two_homographs_and_their_quranic_passages_stay_separate(self):
        a=get('entries_adjectives_material_20261025.json','ind_adjective_material_20261025_086')
        b=get('entries_bayna_textbook_v3u11_20261210.json','bayna_textbook_v3u11_023')
        self.assertEqual((a['arabic'], b['arabic']),('رَطْبٌ','رُطَبٌ'))
        self.assertEqual((a['source_provenance']['quran_reference'],b['source_provenance']['quran_reference']),('6:59','19:25'))
        self.assertEqual(a['examples_ar'][2],n('وَلَا رَطْبٍ وَلَا يَابِسٍ إِلَّا فِي كِتَابٍ مُبِينٍ'))
        self.assertEqual(b['source_provenance']['printed_singular'],'رُطَبَةٌ')
        self.assertEqual(b['examples_ar'][0],n('وَهُزِّي إِلَيْكِ بِجِذْعِ النَّخْلَةِ تُسَاقِطْ عَلَيْكِ رُطَبًا جَنِيًّا'))

    def test_last_rows_preserve_source_and_open_question(self):
        file='entries_bayna_print156_left_late_20261214.json'
        a,b,c=[get(file,'bayna_print156_20261214_%03d'%i) for i in (9,10,11)]
        self.assertEqual(a['source_provenance']['printed_plural'],'أَرْطَالٌ')
        self.assertEqual(b['source_provenance']['printed_masdar'],'رُطَانَةً')
        self.assertEqual(b['visual_verification']['status'],'printed_headword_verified_open_source_discrepancy')
        self.assertEqual(b['example_evidence'][0],'printed_source_example_historical_attribution_pending')
        self.assertEqual(c['source_provenance']['cross_reference'],'رِعْدِيدٌ')
