import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(text):
    return normalize('NFC',text)

class BaynaPrint167RightEndTest(unittest.TestCase):
    def test_time_and_three_new_headwords_preserve_print_examples(self):
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        name='entries_bayna_print167_right_end_20261214.json'
        self.assertIn('assets/data/'+name,manifest['files'])
        old=next(x for x in json.loads((D/'entries_bayna_textbook_v2u11_20261210.json').read_text())['entries']
                 if x['id']=='bayna_textbook_v2u11_033')
        b,c,d=json.loads((D/name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (b,c,d)],list(map(n,['زَمْجَرَ','زُمْرَةٌ','زُمُرُّدٌ'])))
        for row in (old,b,c,d):
            p=row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(167,171,'right'))
        self.assertEqual(old['source_provenance']['printed_plurals'],['أَزْمِنَةٌ','أَزْمَانٌ'])
        self.assertEqual(old['example_evidence'][:2],['printed_source_example']*2)
        self.assertEqual(c['source_provenance']['quran_reference'],'39:73')
        self.assertEqual(c['example_evidence'][2],'printed_quran_excerpt')
        self.assertEqual(c['examples_ar'][2],n('وَسِيقَ الَّذِينَ اتَّقَوْا رَبَّهُمْ إِلَى الْجَنَّةِ زُمَرًا'))
        self.assertIn(n('زُمُرُّدَةٌ'),d['grammar'][0])
