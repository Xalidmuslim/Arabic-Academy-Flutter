import json
from pathlib import Path
import unittest

D = Path('assets/data')


def get(fname, ident):
    return next(e for e in json.loads((D / fname).read_text())['entries'] if e['id'] == ident)


class BaynaPrint162RightOpenTest(unittest.TestCase):
    def test_existing_salary_plural_is_a_print_cross_reference(self):
        e = get('entries_bayna_textbook_v4u05_20261211.json', 'bayna_textbook_v4u05_022')
        self.assertEqual(e['source_provenance']['cross_reference'], 'رَاتِبٌ')
        self.assertEqual(e['book_references'][0]['printed_glossary_position'], 22)

    def test_portico_preserves_existing_form_and_records_printed_damma(self):
        e = get('entries_editorial_architecture_20261026.json', 'editorial_architecture_20261026_008')
        self.assertEqual(e['arabic'], 'رِوَاقٌ')
        self.assertEqual(e['source_provenance']['printed_headword'], 'رُوَاقٌ')
        self.assertEqual(e['book_references'][0]['printed_glossary_position'], 23)

    def test_novel_and_narration_variants_retain_two_printed_examples(self):
        e = get('entries_semantic_disambiguation_20261025.json', 'semantic_polysemy_20261025_070')
        self.assertEqual(e['source_provenance']['pdf_page'], 166)
        self.assertEqual(e['example_evidence'][:2], ['printed_source_example'] * 2)
        self.assertEqual(len(e['examples_ar']), len(e['example_evidence']))
