import json, unicodedata, unittest
from pathlib import Path
from validate_dictionary import load_corpus
D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print326_right_tail_20261217.json'
def read(f): return json.loads((D/f).read_text())
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)
def n(s): return unicodedata.normalize("NFC",s)

class PrintedPage326RightTail(unittest.TestCase):
    def test_existing_dependence_not_mixed_with_approval(self):
        words={n(x['arabic']):x['id'] for x in load_corpus()['entries']}
        self.assertEqual(words['مُعْتَمِدٌ'],'bayna_textbook_v3u09_048')
        self.assertEqual(words['مُعْتَمَدٌ'],'ind_adjective_cognition_20261025_081')
        x=by_id('entries_bayna_textbook_v3u09_20261210.json','bayna_textbook_v3u09_048')
        self.assertEqual(x['examples_ar'][0],n('هَذَا الصَّبِيُّ مُعْتَمِدٌ عَلَى وَالِدَيْهِ فِي كُلِّ شَيْءٍ.'))

    def test_noun_crosses_column_and_both_senses_of_miracle(self):
        self.assertIn('assets/data/'+F,read('corpus_manifest.json')['files'])
        x,=read(F)['entries']
        self.assertEqual(x['arabic'],'مَعْتُوهٌ')
        x=by_id('entries.json','l1u9_001')
        self.assertEqual(x['source_provenance']['example_continuation_column'],'left')
        self.assertEqual(x['examples_ar'][0],n('لِسَانُ الْعَرَبِ أَكْبَرُ مُعْجَمٍ عَرَبِيٍّ.'))
        x=by_id('entries_level3_01_02.json','l3u01_001')
        self.assertEqual(x['examples_ar'][1],n('كَانَ وُصُولُ الْإِنْسَانِ إِلَى الْقَمَرِ مُعْجِزَةً عِلْمِيَّةً.'))
        self.assertTrue(any(n('مَجَازِيٌّ') in y for y in x['additional_meanings_ar']))
