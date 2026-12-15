import json
import unittest
import unicodedata
from pathlib import Path


class Print184RightTopTest(unittest.TestCase):
    def test_crossrefs_and_bracelet_variants(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print184_right_top_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        grazers, shores, bracelet = json.loads((d/f).read_text())['entries']
        self.assertEqual(grazers['source_provenance']['cross_reference'], n('سَائِمَةٌ'))
        self.assertEqual(shores['source_provenance']['cross_reference'], n('سَاحِلٌ'))
        self.assertEqual(bracelet['source_provenance']['printed_variants'], [n('سِوَارٌ'), n('سُوَارٌ')])
        self.assertEqual(bracelet['examples_ar'][1], n('فَلَوْلَا أُلْقِيَ عَلَيْهِ أَسْوِرَةٌ مِنْ ذَهَبٍ'))
        self.assertEqual(bracelet['example_evidence'][1], 'printed_quran_excerpt')
        e = next(r for r in json.loads((d/'entries_bayna_textbook_v2u07_20261210.json').read_text())['entries']
                 if r['id'] == 'bayna_textbook_v2u07_032')
        self.assertEqual(e['source_provenance']['printed_page'], 184)
        self.assertEqual(e['book_references'][0]['printed_glossary_page'], 201)
        self.assertIn('https://vocabularies.unesco.org/unesco/ar/page/concept3580', e['sources'])
