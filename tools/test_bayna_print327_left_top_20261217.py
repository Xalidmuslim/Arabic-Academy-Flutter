import json, unicodedata, unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print327_left_top_20261217.json'
def read(f): return json.loads((D/f).read_text())
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)
def n(s): return unicodedata.normalize("NFC",s)

class PrintedPage327LeftTop(unittest.TestCase):
    def test_exact_printed_quotes_and_headwords(self):
        self.assertIn('assets/data/'+F,read('corpus_manifest.json')['files'])
        a,b,c=read(F)['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c)],['مَعْشَرٌ','مَعْصِيَةٌ','مِعْطَارٌ'])
        self.assertEqual(a['source_provenance']['quran_reference'],'6:130')
        self.assertEqual(a['examples_ar'][2],n('يَا مَعْشَرَ الْجِنِّ وَالْإِنْسِ أَلَمْ يَأْتِكُمْ رُسُلٌ مِنْكُمْ'))
        self.assertEqual(b['source_provenance']['quran_reference'],'58:8')
        self.assertEqual(b['examples_ar'][3],n('وَيَتَنَاجَوْنَ بِالْإِثْمِ وَالْعُدْوَانِ وَمَعْصِيَةِ الرَّسُولِ'))
        self.assertEqual(b['example_evidence'][2],'printed_source_example')

    def test_coat_keeps_both_ids(self):
        for f,i in [('entries.json','l1u2_029'),('entries_practical_textiles_20261025.json','editorial_textiles_20261025_032')]:
            x=by_id(f,i)
            self.assertEqual(x['source_provenance']['printed_page'],327)
            self.assertEqual(x['examples_ar'][1],n('فِي هَذَا الْمَحَلِّ مَعَاطِفُ حَدِيثَةٌ.'))
            expected = ['printed_source_example','printed_source_example','editorial_example_i3rab_reviewed']
            if i == 'l1u2_029':
                expected += ['printed_textbook_lesson_example']
            self.assertEqual(x['example_evidence'], expected)
