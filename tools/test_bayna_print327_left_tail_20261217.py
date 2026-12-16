import json, unicodedata, unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print327_left_tail_20261217.json'
def read(f): return json.loads((D/f).read_text())
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)
def n(s): return unicodedata.normalize("NFC",s)

class PrintedPage327LeftTail(unittest.TestCase):
    def test_exact_printed_horse_hadith_and_new_headwords(self):
        self.assertIn('assets/data/'+F,read('corpus_manifest.json')['files'])
        a,b,c=read(F)['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c)],list(map(n,['مَعْقُودٌ','مَعْقُولٌ','مُعَلَّبٌ'])))
        self.assertEqual(a['examples_ar'][0],n('الْخَيْلُ مَعْقُودٌ فِي نَوَاصِيهَا الْخَيْرُ إِلَى يَوْمِ الْقِيَامَةِ'))
        self.assertEqual(a['example_evidence'][0],'printed_hadith_full')
        self.assertTrue(any(x.startswith('مُنَاسِبٌ') for x in b['additional_meanings_ar']))

    def test_annexed_headword_and_physical_hanging_preserve_ids(self):
        x=by_id('entries_bayna_textbook_v2u03_20261210.json','bayna_textbook_v2u03_062')
        self.assertEqual(x['arabic'],'مُعْظَمُ')
        self.assertEqual(x['examples_ar'][0],n('وَصَلَ مُعْظَمُ الطُّلَّابِ.'))
        x=by_id('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_112')
        self.assertTrue(x['meaning_ar'].startswith(n('تَوَقَّفَ')))
        self.assertEqual(x['examples_ar'][0],n('الصُّورَةُ مُعَلَّقَةٌ عَلَى الْجِدَارِ.'))
        self.assertEqual(x['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
