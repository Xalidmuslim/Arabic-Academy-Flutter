import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def n(s): return normalize('NFC',s)
class BaynaPrint168LeftOpenTest(unittest.TestCase):
    def test_caption_group_kept_separate_and_four_cross_refs(self):
        name='entries_bayna_print168_left_open_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        b,c,d=json.loads((D/name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (b,c,d)],list(map(n,['زَوَارِقُ','زَوَالٌ','زَوَايَا'])))
        a=next(x for x in json.loads((D/'entries.json').read_text())['entries'] if x['id']=='l2u03_001')
        self.assertGreaterEqual(len(a['book_references']),2)
        self.assertEqual([x['source_provenance']['cross_reference'] for x in (a,b,c,d)],list(map(n,['زَوَّجَ','زَوْرَقٌ','زَالَ','زَاوِيَةٌ'])))
        self.assertIn(n('زَالَ يَزُولُ'),c['usage_note_ar'])
        for row in (a,b,c,d):
            v=row['source_provenance'];self.assertEqual((v['printed_page'],v['pdf_page'],v['print_column']),(168,172,'left'))
            self.assertTrue(all(x=='editorial_example_i3rab_reviewed' for x in row['example_evidence']))
