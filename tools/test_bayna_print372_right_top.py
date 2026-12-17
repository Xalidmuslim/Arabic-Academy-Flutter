from pathlib import Path
import json
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]
F='assets/data/entries_bayna_print372_right_top_20261217.json'
def n(s): return normalize('NFC',s)
def rows(): return json.loads((ROOT/F).read_bytes())['entries']

class Print372RightTop(unittest.TestCase):
    def test_six_printed_entries(self):
        rr=rows()
        self.assertEqual([x['arabic'] for x in rr],list(map(n,['هَوْجَاءُ','هَوْدَجٌ','هَوَسٌ','هَوْلٌ','هَوَى','هَوِيَ'])))
        self.assertEqual([x['id'] for x in rr],[f'bayna_print372_right_top_20261217_{i}' for i in range(1870,1876)])
        self.assertTrue(all(x['source_provenance']['pdf_page']==375 for x in rr))
        self.assertTrue(all(x['example_evidence'][0]=='printed_source_example' for x in rr))
    def test_weak_verbs_and_verse_bounds(self):
        fall,love=rows()[-2:]
        self.assertIn(n('يَهْوِي'),fall['grammar'][0]); self.assertIn(n('يَهْوَى'),love['grammar'][0])
        self.assertTrue(fall['examples_ar'][1].startswith(n('وَمَنْ يُشْرِكْ')))
        self.assertTrue(fall['examples_ar'][1].endswith(n('مَكَانٍ سَحِيقٍ')))
        self.assertEqual(love['examples_ar'][1],n('إِنْ يَتَّبِعُونَ إِلَّا الظَّنَّ وَمَا تَهْوَى الْأَنْفُسُ'))
        self.assertTrue(all(x['example_evidence'][1]=='printed_quran_excerpt' for x in [fall,love]))
    def test_number_and_no_invented_antonyms(self):
        reckless,palanquin,obsession,horror,*tail=rows()
        self.assertEqual(reckless['source_provenance']['printed_plural'],n('هُوجٌ'))
        self.assertEqual(horror['source_provenance']['printed_plural'],n('أَهْوَالٌ'))
        self.assertEqual(palanquin['antonyms'],[])
        self.assertEqual(obsession['antonyms'],[])
        self.assertIn(F,json.loads((ROOT/'assets/data/corpus_manifest.json').read_bytes())['files'])
if __name__=='__main__': unittest.main()
