import json, unicodedata, unittest
from pathlib import Path
from validate_dictionary import load_corpus
D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print328_left_top_20261217.json'
def read(f): return json.loads((D/f).read_text())
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)
def n(s): return unicodedata.normalize("NFC",s)

class PrintedPage328LeftTop(unittest.TestCase):
    def test_water_and_helper_keep_distinct_vocalizations(self):
        self.assertIn('assets/data/'+F,read('corpus_manifest.json')['files'])
        a,b=read(F)['entries']
        self.assertEqual([a['arabic'],b['arabic']],['مَعِينٌ','مَغَارِبَةٌ'])
        self.assertEqual(a['source_provenance']['root_analysis_status'],'two_attested_analyses_no_preference')
        self.assertEqual(a['examples_ar'][1], 'فَمَنْ يَأْتِيكُمْ بِمَاءٍ مَعِينٍ')
        self.assertEqual(a['source_provenance']['quran_reference'],'67:30')
        w={n(x['arabic']):x['id'] for x in load_corpus()['entries']}
        self.assertEqual(w['مُعِينٌ'],'bayna_textbook_v4u12_052')
        self.assertEqual(w[n('مُعَيَّنٌ')],'bayna_textbook_v2u05_057')
        self.assertEqual(w['مَعِينٌ'],'bayna_print328_left_top_20261217_1368')

    def test_livelihood_quote_ends_at_printed_boundary(self):
        x=by_id('entries_bayna_textbook_v4u06_20261211.json','bayna_textbook_v4u06_034')
        self.assertEqual(x['source_provenance']['quran_reference'],'43:32')
        self.assertEqual(x['examples_ar'][2],'نَحْنُ قَسَمْنَا بَيْنَهُمْ مَعِيشَتَهُمْ')
        self.assertEqual(x['example_evidence'][2],'printed_quran_excerpt')
