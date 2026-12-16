import json, unicodedata, unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print326_left_tail_20261217.json'
def read(f): return json.loads((D/f).read_text())
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)
def n(s): return unicodedata.normalize("NFC",s)

class PrintedPage326LeftTail(unittest.TestCase):
    def test_exact_printed_quran_boundaries(self):
        rows=read(F)['entries']
        self.assertIn('assets/data/'+F,read('corpus_manifest.json')['files'])
        self.assertEqual([x['arabic'] for x in rows],list(map(n,['مَعْدُودٌ','مُعَذَّبٌ','مَعْذِرَةٌ'])))
        self.assertEqual([x['source_provenance']['quran_reference'] for x in rows],['2:203','26:213','40:52'])
        self.assertEqual([x['examples_ar'][1] for x in rows],list(map(n,[
            'وَاذْكُرُوا اللَّهَ فِي أَيَّامٍ مَعْدُودَاتٍ',
            'فَلَا تَدْعُ مَعَ اللَّهِ إِلَهًا آخَرَ فَتَكُونَ مِنَ الْمُعَذَّبِينَ',
            'يَوْمَ لَا يَنْفَعُ الظَّالِمِينَ مَعْذِرَتُهُمْ'])))
        self.assertEqual([x['example_evidence'][1] for x in rows],['printed_quran_excerpt','printed_quran_full_verse','printed_quran_excerpt'])

    def test_metal_adjective_keeps_textbook_record(self):
        x=by_id('entries_bayna_textbook_v2u13_20261210.json','bayna_textbook_v2u13_038')
        self.assertEqual(x['source_provenance']['print_column'],'left')
        self.assertEqual(x['examples_ar'][:2],list(map(n,['فِي بِلَادِي صِنَاعَاتٌ مَعْدِنِيَّةٌ.','هَذِهِ أَسْلَاكٌ مَعْدِنِيَّةٌ.'])))
        self.assertEqual(x['example_evidence'],['printed_source_example','printed_source_example','editorial_example_i3rab_reviewed'])
        self.assertTrue(any(r['chapter']==13 for r in x['book_references']))
