import json, unicodedata, unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print326_right_top_20261217.json'
def read(f): return json.loads((D/f).read_text())
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)
def n(s): return unicodedata.normalize("NFC",s)

class PrintedPage326RightTop(unittest.TestCase):
    def test_exact_quote_bounds_and_new_entries(self):
        weather=by_id('entries.json','l1u10_015')
        self.assertEqual(weather['examples_ar'][0],n('الْجَوُّ مُعْتَدِلٌ هَذِهِ الْأَيَّامَ.'))
        self.assertEqual(weather['source_provenance']['printed_page'],326)
        self.assertIn('assets/data/'+F,read('corpus_manifest.json')['files'])
        a,b=read(F)['entries']
        self.assertEqual([a['arabic'],b['arabic']],['مُعْتَرِضٌ','مُعْتَقَدٌ'])
        self.assertEqual(b['examples_ar'],[n('لِكُلِّ أُمَّةٍ مُعْتَقَدٌ تُدَافِعُ عَنْهُ.')])

    def test_place_is_not_mixed_with_person(self):
        x=by_id('entries_bayna_textbook_v3u06_20261210.json','bayna_textbook_v3u06_043')
        self.assertEqual(x['source_provenance']['printed_sense'],'detention_place_not_person')
        self.assertTrue(x['meaning_ar'].startswith('شَخْصٌ'))
        self.assertTrue(x['additional_meanings_ar'][0].startswith('مَكَانٌ'))
        self.assertEqual(x['example_evidence'],['printed_source_example','printed_source_example','editorial_example_i3rab_reviewed'])
        self.assertEqual(x['examples_ar'][2],n('سَأَلَ الْمُحَامِي عَنِ الْمُعْتَقَلِ.'))
