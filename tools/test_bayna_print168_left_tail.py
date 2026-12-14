import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def n(s): return normalize('NFC',s)
class BaynaPrint168LeftTailTest(unittest.TestCase):
    def test_tornado_metaphor_and_spanning_example_stable_id(self):
        name='entries_bayna_print168_left_tail_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        a,=json.loads((D/name).read_text())['entries']
        self.assertEqual(a['arabic'],n('زَوْبَعَةٌ'))
        self.assertEqual(a['source_provenance']['printed_plural'],n('زَوَابِعُ'))
        self.assertTrue(any(n('ضَجَّةٌ') in x for x in a['additional_meanings_ar']))
        self.assertTrue(a['examples_ar'][0].endswith(n('فِي وَسَائِلِ الْإِعْلَامِ.')))
        b=next(x for x in json.loads((D/'entries.json').read_text())['entries'] if x['id']=='l2u03_033')
        self.assertGreaterEqual(len(b['book_references']),2)
        self.assertIn(n('زَيْدًا بْنَ حَارِثَةَ'),b['examples_ar'][0])
        self.assertIn(n('زَيْدَ بْنَ حَارِثَةَ'),b['usage_note_ar'])
        self.assertEqual(b['source_provenance']['printed_example_continues_on'],{'printed_page':169,'pdf_page':173})
        for row in (a,b):
            v=row['source_provenance'];self.assertEqual((v['printed_page'],v['pdf_page'],v['print_column']),(168,172,'left'))
