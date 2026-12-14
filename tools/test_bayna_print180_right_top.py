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
        self.assertEqual([x.get('printed_glossary_position') for x in r['book_references']], [31, None, 33])
        s = row('entries_nouns_education_20261025.json', 'ind_noun_education_20261025_126')
        self.assertEqual(s['source_provenance']['cross_reference'], 'سَكَنَ')
        self.assertTrue(s['additional_meanings_ar'])
