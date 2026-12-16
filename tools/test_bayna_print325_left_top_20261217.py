import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print325_left_top_20261217.json'

def read(name): return json.loads((D/name).read_text())
def n(s): return unicodedata.normalize("NFC",s)
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)

class PrintedPage325LeftTop(unittest.TestCase):
    def test_plural_refs_and_distinct_landmark_senses(self):
        manifest=read('corpus_manifest.json')
        self.assertIn('assets/data/'+F, manifest['files'])
        a,b,c=read(F)['entries']
        self.assertEqual([(x['arabic'],x['source_provenance']['cross_reference']) for x in (a,b)],[('مَعَاصٍ','مَعْصِيَةٌ'),('مَعَاطِفُ','مِعْطَفٌ')])
        self.assertEqual(c['arabic'],'مَعَالِمُ')
        self.assertEqual(len(c['additional_meanings_ar']),1)
        self.assertEqual(c['examples_ar'][2],n('اِخْتَفَتْ مَعَالِمُ الطَّرِيقِ بَعْدَ الْمَطَرِ.'))

    def test_treatment_preserves_technical_and_printed_examples(self):
        for f,i in [('entries_level4_draft_03_04.json','l4draft04_026'),('entries_level2_15_16.json','l2u15_026')]:
            x=by_id(f,i)
            self.assertEqual(x['source_provenance']['printed_page'],325)
            self.assertEqual(x['examples_ar'][1],n('يَنْبَغِي مُعَالَجَةُ الْخَطَأِ بِاللِّينِ لَا بِالشِّدَّةِ.'))
            self.assertEqual(x['example_evidence'],['printed_source_example','printed_source_example','editorial_example_i3rab_reviewed'])
        x=by_id('entries_bayna_textbook_v4u06_20261211.json','bayna_textbook_v4u06_033')
        self.assertEqual(x['examples_ar'][0],n('كَانَ رَجُلًا طَيِّبَ الْمُعَاشَرَةِ.'))
