import json
from pathlib import Path
import unittest


class HousingPlaces(unittest.TestCase):
    def test_exact_published_city_witnesses_preserve_old_index_and_identity(self):
        rows = {e['id']: e for e in json.loads(
            Path('assets/data/entries.json').read_text())['entries']}
        for key, oldpos, order in [('l1u6_031', 35, 81), ('l1u6_032', 29, 82)]:
            with self.subTest(key=key):
                row = rows[key]
                refs = row['book_references']
                witness, = [r for r in refs if (r['book'], r['chapter']) == (1, 3)]
                self.assertEqual(witness['source_type'], 'print_textbook_lesson_word')
                self.assertEqual((witness['index'], witness['part'], witness['printed_lesson_page'],
                                  witness['pdf_lesson_page']), (order, 1, 65, 87))
                self.assertNotIn('printed_glossary_position', witness)
                older, = [r for r in refs if (r['book'], r['chapter']) == (1, 6)]
                self.assertEqual(older['printed_glossary_position'], oldpos)
                self.assertEqual(row['antonyms'], [])
                self.assertEqual(len(row['examples_ar']), len(row['example_evidence']))
        self.assertIn('طَابَةُ', ' '.join(rows['l1u6_032']['synonyms']))
        self.assertNotIn('source_provenance', rows['l1u6_032'])
        self.assertEqual(rows['l1u6_031']['source_provenance']['pdf_page'], 336)
