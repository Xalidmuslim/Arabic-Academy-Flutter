import json, unicodedata, unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print327_right_top_20261217.json'
def read(f): return json.loads((D/f).read_text())
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)
def n(s): return unicodedata.normalize("NFC",s)

class PrintedPage327RightTop(unittest.TestCase):
    def test_three_restored_heads_and_proper_quote_extent(self):
        self.assertIn('assets/data/'+F,read('corpus_manifest.json')['files'])
        a,b,c=read(F)['entries']
        self.assertEqual([a['arabic'],b['arabic'],c['arabic']],['مِعْرَاجٌ','مَعْرَكَةٌ','مُعَسْكَرٌ'])
        self.assertEqual(a['source_provenance']['quran_reference'],'43:33')
        self.assertEqual(a['examples_ar'][1], 'وَمَعَارِجَ عَلَيْهَا يَظْهَرُونَ')
        self.assertEqual(b['examples_ar'][0], 'قُتِلَ كَثِيرٌ مِنَ الْجُنُودِ فِي الْمَعْرَكَةِ.')

    def test_exhibition_and_knowledge_keep_original_ids(self):
        x=by_id('entries.json','l1u12_006')
        self.assertEqual(x['examples_ar'][0],n('زُرْنَا مَعْرِضَ الْكِتَابِ أَمْسِ.'))
        self.assertEqual(len(x['example_evidence']),4)
        x=by_id('entries.json','l2u05_009')
        self.assertEqual(x['examples_ar'][1],n('لِي مَعْرِفَةٌ حَمِيمَةٌ بِعَامِرٍ.'))
        self.assertTrue(any(y.startswith('صِلَةٌ') for y in x['additional_meanings_ar']))

    def test_known_and_kind_senses_keep_parallel_verse_references(self):
        x=by_id('entries_level3_11_12.json','l3u11_018')
        self.assertTrue(any(y.startswith(n('الْفِعْلُ الْحَسَنُ')) for y in x['additional_meanings_ar']))
        self.assertEqual(x['source_provenance']['quran_reference'],'3:104; 3:114; 9:71')
        self.assertEqual(x['example_evidence'][3],'printed_quran_excerpt')
