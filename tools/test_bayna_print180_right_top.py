import json
import unittest
from pathlib import Path
class Print180RightTopTest(unittest.TestCase):
    def test_senses_and_stable_sources(self):
        def row(name, uid):
            return next(x for x in json.loads((Path('assets/data') / name).read_text())['entries'] if x['id'] == uid)
        r = row('entries.json', 'l1u3_029')
        self.assertIn('source_provenance', r)
        self.assertEqual(r['source_provenance']['quran_reference'], '14:45')
        self.assertEqual(r['source_provenance']['pdf_page'], 184)
        old_refs = [x for x in r['book_references']
                    if (x.get('book'), x.get('chapter')) in {(1, 3), (2, 3), (4, 3)}]
        self.assertEqual([(x['book'], x['chapter'], x.get('printed_glossary_position'))
                          for x in old_refs], [(1, 3, 31), (2, 3, None), (4, 3, 33)])
        s = row('entries_nouns_education_20261025.json', 'ind_noun_education_20261025_126')
        self.assertEqual(s['source_provenance']['cross_reference'], 'سَكَنَ')
        self.assertTrue(s['additional_meanings_ar'])
