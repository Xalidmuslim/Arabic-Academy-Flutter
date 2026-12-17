import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'assets/data'
F='entries_bayna_print372_middle_20261217.json'
def n(s): return normalize('NFC',s)
def rows(f): return json.loads((D/f).read_bytes())['entries']

class Print372Middle(unittest.TestCase):
    def test_existing_ids_and_textbook_links(self):
        pronoun=next(x for x in rows('entries.json') if x['id']=='level1_topic1_051')
        noun=next(x for x in rows('entries_bayna_textbook_v2u08_20261210.json') if x['id']=='bayna_textbook_v2u08_050')
        self.assertEqual(pronoun['book_references'][0]['printed_glossary_position'],42)
        self.assertEqual(noun['book_references'][0]['printed_glossary_position'],50)
        self.assertEqual(pronoun['antonyms'],[])
        self.assertEqual(noun['source_provenance']['continued_on_column'],'left')
        self.assertEqual(pronoun['examples_ar'][1],n('فَأَلْقَى عَصَاهُ فَإِذَا هِيَ ثُعْبَانٌ مُبِينٌ'))
        self.assertEqual(noun['examples_ar'][2],n('أَنِّي أَخْلُقُ لَكُمْ مِنَ الطِّينِ كَهَيْئَةِ الطَّيْرِ'))
        self.assertEqual(len(noun['examples_ar']),len(noun['example_evidence']))
        self.assertIn(n('أَيْنَ تُوجَدُ هَيْئَةُ الْأُمَمِ الْمُتَّحِدَةِ؟'),noun['examples_ar'])
    def test_forms_are_distinct_and_in_scan_order(self):
        rr=rows(F)
        self.assertEqual([x['arabic'] for x in rr],list(map(n,['هَيَّأَ','هَيَّا','هَيَا','هَيْتَ'])))
        self.assertEqual([x['source_provenance']['print_column'] for x in rr],['right','left','left','left'])
        self.assertEqual(rr[-1]['examples_ar'][0],n('وَقَالَتْ هَيْتَ لَكَ'))
        self.assertEqual(rr[-1]['example_evidence'][0],'printed_quran_excerpt')
        self.assertIn('assets/data/'+F,json.loads((D/'corpus_manifest.json').read_bytes())['files'])
if __name__=='__main__': unittest.main()
