import json
import unittest
from pathlib import Path
class Print180LeftTopTest(unittest.TestCase):
    def test_verb_noun_and_adjective_have_distinct_print_scopes(self):
        D = Path('assets/data')
        name = 'entries_bayna_print180_left_top_20261214.json'
        self.assertIn(name, (D/'corpus_manifest.json').read_text())
        def row(f,id):
            return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==id)
        v = row(name,'bayna_print180_20261214_010')
        self.assertEqual(v['source_provenance']['quran_reference'],'22:73')
        self.assertTrue(v['examples_ar'][2].endswith('يَسْتَنْقِذُوهُ'))
        n = row('entries_bayna_textbook_v3u11_20261210.json','bayna_textbook_v3u11_030')
        self.assertEqual(n['source_provenance']['evidence_scope'],'printed_numbered_nominal_sense_under_verb')
        self.assertEqual(n['book_references'][0]['printed_glossary_position'],30)
        a = row('entries_bayna_textbook_v4u09_20261211.json','bayna_textbook_v4u09_028')
        self.assertEqual(a['book_references'][0]['printed_glossary_position'],28)
