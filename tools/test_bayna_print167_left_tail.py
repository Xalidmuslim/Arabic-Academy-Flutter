import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(s): return normalize('NFC',s)
class BaynaPrint167LeftTailTest(unittest.TestCase):
    def test_book_spellings_are_distinct_from_editorial_forms(self):
        name='entries_bayna_print167_left_tail_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        a,b,c,d=json.loads((D/name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c,d)],list(map(n,['زَنَدَ','زَنْدٌ','زَنْدَقَةٌ','زِنْزَانَةٌ'])))
        self.assertEqual(len({x['id'] for x in (a,b,c,d)}),4)
        for row in (a,b,c,d):
            v=row['source_provenance']
            self.assertEqual((v['printed_page'],v['pdf_page'],v['print_column']),(167,171,'left'))
            self.assertEqual(row['book_references'],[])
        self.assertEqual(a['source_provenance']['printed_present'],n('يَزْنِدُ'))
        self.assertEqual(a['source_provenance']['printed_imperative_in_sentence'],n('فَأَزْنِدْهَا'))
        self.assertEqual(a['source_provenance']['editorial_form_in_same_context'],n('فَازْنِدْهَا'))
        self.assertIn(n('يَزْنُدُ'),a['grammar'][0]); self.assertIn(n('أَزْنُدٌ'),b['grammar'][0])
        self.assertTrue(c['source_provenance']['print_gloss_switches_from_concept_to_person'])
        self.assertIn(n('مُنْفَرِدًا'),d['examples_ar'][0])
