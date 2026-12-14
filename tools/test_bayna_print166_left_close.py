import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(text):
    return normalize('NFC',text)
def get(name,id):
    return next(x for x in json.loads((D/name).read_text())['entries'] if x['id']==id)

class BaynaPrint166LeftCloseTest(unittest.TestCase):
    def test_purity_and_zakat_are_not_the_same_verb(self):
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        name='entries_bayna_print166_left_close_20261214.json'
        self.assertIn('assets/data/'+name,manifest['files'])
        noun_a=get('entries_level2_11_12.json','l2u11_005')
        noun_b=get('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_073')
        cold=get('entries.json','l1u15_016')
        a,d=json.loads((D/name).read_text())['entries']
        self.assertEqual([a['arabic'],d['arabic']],list(map(n,['زَكَا','زَلَّ'])))
        for row in [noun_a,noun_b,cold,a,d]:
            p=row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(166,170,'left'))
        for row in [noun_a,noun_b]:
            p=row['source_provenance']
            self.assertEqual(p['cross_reference'],'زَكَا')
            self.assertEqual(p['printed_examples_under_headword'],'زَكَا')
            self.assertEqual(p['quran_reference_kind'],'parallel_phrase_not_unique_in_print')
            self.assertIn(n('النَّمَاءِ'),row['additional_meanings_ar'][0])
        self.assertEqual(a['examples_ar'][2],n('فَلَا تُزَكُّوا أَنْفُسَكُمْ هُوَ أَعْلَمُ بِمَنِ اتَّقَى'))
        self.assertEqual(d['examples_ar'][1],n('فَتَزِلَّ قَدَمٌ بَعْدَ ثُبُوتِهَا'))
        self.assertIn(n('أُصِبْتُ بِالزُّكَامِ.'),cold['examples_ar'])
