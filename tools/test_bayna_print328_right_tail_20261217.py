import json, unicodedata, unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
F='entries_bayna_print328_right_tail_20261217.json'
def read(f): return json.loads((D/f).read_text())
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)
def n(s): return unicodedata.normalize("NFC",s)

class PrintedPage328RightTail(unittest.TestCase):
    def test_aid_headword_and_passive_example(self):
        self.assertIn('assets/data/'+F,read('corpus_manifest.json')['files'])
        x,=read(F)['entries']
        self.assertEqual(x['arabic'],'مَعُونَةٌ')
        self.assertEqual(x['examples_ar'][0],'أُرْسِلَتْ مَعُونَاتٌ كَثِيرَةٌ إِلَيْهِمْ.')

    def test_existing_meaning_and_criteria_keep_separate_examples(self):
        x=by_id('entries_level2_07_08.json','l2u07_019')
        self.assertEqual(x['source_provenance']['printed_page'],328)
        self.assertEqual(x['examples_ar'][:3],list(map(n,['مَا مَعْنَى كَلِمَةِ مُعْجَمٍ؟','لَمْ أَفْهَمْ مَعْنَى هَذِهِ الْعِبَارَةِ.','يَضُمُّ هَذَا الْمُعْجَمُ مَعَانِيَ الْكَلِمَاتِ.'])))
        self.assertTrue(x['book_references'])
        x=by_id('entries_level2_07_08.json','l2u08_011')
        self.assertTrue(any(y.startswith(n('شَرْطٌ')) for y in x['additional_meanings_ar']))
        self.assertEqual(x['example_evidence'],['printed_source_example','printed_source_example','editorial_example_i3rab_reviewed'])
