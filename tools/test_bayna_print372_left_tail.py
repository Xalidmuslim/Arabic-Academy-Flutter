import json
import unittest
from pathlib import Path
from unicodedata import normalize
D=Path(__file__).resolve().parents[1]/'assets/data'
F='entries_bayna_print372_left_tail_20261217.json'
def rows(name): return json.loads((D/name).read_bytes())['entries']
def n(s): return normalize('NFC',s)

class BaynaPrint372LeftTail(unittest.TestCase):
    def test_new_ids_and_printed_order(self):
        rr=rows(F)
        self.assertEqual([x['arabic'] for x in rr],list(map(n,['هَيْجَاءُ','هَيْفَاءُ','هَيْكَلٌ','هَيِّنٌ','هَيْهَاتَ'])))
        self.assertEqual([x['id'] for x in rr],[f'bayna_print372_left_tail_20261217_{i}' for i in range(1880,1885)])
        self.assertEqual(len(rr[2]['additional_meanings_ar']),3)
        self.assertEqual(rr[2]['example_evidence'],['printed_source_example']*4)
        self.assertIn('assets/data/'+F,json.loads((D/'corpus_manifest.json').read_bytes())['files'])
    def test_quran_witnesses_and_stable_existing_ids(self):
        root='entries_bayna_textbook_'
        verb=next(x for x in rows(root+'v2u14_20261210.json') if x['id']=='bayna_textbook_v2u14_060')
        masdar=next(x for x in rows(root+'v2u09_20261210.json') if x['id']=='bayna_textbook_v2u09_067')
        self.assertEqual(verb['book_references'][0]['printed_glossary_position'],60)
        self.assertEqual(masdar['book_references'][0]['printed_glossary_position'],67)
        self.assertEqual(verb['examples_ar'][0],n('وَمُهَيْمِنًا عَلَيْهِ'))
        self.assertEqual(verb['example_evidence'][0],'printed_quran_excerpt')
        self.assertEqual(masdar['source_provenance']['cross_reference'],n('هَيْمَنَ'))
        _,_,_,easy,far=rows(F)
        self.assertEqual(easy['source_provenance']['quran_reference'],'19:9')
        self.assertEqual(easy['examples_ar'][1],n('قَالَ كَذَلِكَ قَالَ رَبُّكَ هُوَ عَلَيَّ هَيِّنٌ'))
        self.assertEqual(far['examples_ar'][0],n('هَيْهَاتَ هَيْهَاتَ لِمَا تُوعَدُونَ'))
        self.assertIn(n('صَعْبٌ'),easy['antonyms'])
if __name__=='__main__': unittest.main()
