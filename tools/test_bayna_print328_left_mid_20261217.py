import json
import unittest
from pathlib import Path
D = Path('assets/data')
F = 'entries_bayna_print328_left_mid_20261217.json'
def read(p):
    return json.loads((D/p).read_text())
class Print328LeftMid(unittest.TestCase):
    def test_exact_printed_plurals_have_single_references(self):
        self.assertIn('assets/data/'+F, read('corpus_manifest.json')['files'])
        rows=read(F)['entries']
        self.assertEqual([(r['arabic'],r['source_provenance']['cross_reference']) for r in rows], [
            ('مَغَارِفُ','مِغْرَفَةٌ'), ('مَغَاسِلُ','مَغْسَلَةٌ'), ('مَغَاطِسُ','مَغْطَسٌ')])
        self.assertTrue(all(r['example_evidence']==['editorial_example_i3rab_reviewed'] for r in rows))
    def test_original_examples_and_stable_textbook_adventurer(self):
        x=next(r for r in read('entries_bayna_textbook_v3u05_20261210.json')['entries'] if r['id']=='bayna_textbook_v3u05_033')
        self.assertEqual(x['source_provenance']['pdf_page'],331)
        self.assertEqual(x['example_evidence'][:2],['printed_source_example']*2)
        self.assertTrue(x['book_references'])
