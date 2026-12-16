import json, unicodedata, unittest
from pathlib import Path
from validate_dictionary import load_corpus
D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print328_right_top_20261217.json'
def read(f): return json.loads((D/f).read_text())
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)
def n(s): return unicodedata.normalize("NFC",s)

class PrintedPage328RightTop(unittest.TestCase):
    def test_marked_is_not_teacher_or_landmark(self):
        self.assertIn('assets/data/'+F,read('corpus_manifest.json')['files'])
        words={n(x['arabic']):x['id'] for x in load_corpus()['entries']}
        self.assertEqual(words[n('مُعَلَّمٌ')],'bayna_print328_right_top_20261217_1366')
        self.assertEqual(words[n('مُعَلِّمٌ')],'l1u2_006')
        self.assertIn('مَعْلَمٌ',words)

    def test_open_gloss_and_existing_workshop_id(self):
        x=by_id('entries.json','l2u05_008')
        self.assertEqual(x['visual_verification']['status'],'printed_headword_and_examples_verified_gloss_discrepancy_open')
        self.assertEqual(x['examples_ar'][1],n('لَا تُصَدِّقْ كُلَّ الْمَعْلُومَاتِ الَّتِي تَسْمَعُهَا.'))
        x=by_id('entries_bayna_textbook_v4u16_20261212.json','bayna_textbook_v4u16_045')
        self.assertEqual(x['source_provenance']['printed_page'],328)
        self.assertTrue(any(y.startswith(n('مُخْتَبَرٌ')) for y in x['additional_meanings_ar']))
        self.assertEqual(x['example_evidence'],['printed_source_example']*3+['editorial_example_i3rab_reviewed']*2)
