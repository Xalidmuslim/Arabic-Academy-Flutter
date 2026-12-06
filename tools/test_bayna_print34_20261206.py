"""Printed p. 34: preserved nose ID and distinct breathing and self plurals."""
import json
from pathlib import Path
import unicodedata
import unittest


class Print34Test(unittest.TestCase):
    def test_first_right(self):
        manifest = json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows = [e for p in manifest for e in json.loads(Path(p).read_text())['entries']]
        targets = [
            ('أَنْفٌ', 'l1u15_003', None),
            ('أَنْفَاسٌ', 'bayna_print34_20261206_001', 'نَفَسٌ'),
            ('إِنْفَاقٌ', 'bayna_print34_20261206_002', 'أَنْفَقَ'),
            ('أَنْفُسٌ', 'bayna_print34_20261206_003', 'نَفْسٌ'),
        ]
        for word, card_id, xref in targets:
            with self.subTest(word=word):
                match = [e for e in rows if e['arabic'] == word]
                self.assertEqual([e['id'] for e in match], [card_id])
                entry = match[0]
                prov = entry['source_provenance']
                self.assertEqual((prov['printed_page'], prov['pdf_page']), (34, 38))
                self.assertEqual(prov.get('cross_reference'), xref)
                self.assertEqual(entry['example_evidence'].count('printed_source_example'), int(xref is None))
                if xref is None:
                    self.assertTrue(entry['examples_ar'][0].endswith('وَالْأَنْفَ بِالْأَنْفِ﴾'))
                for s in [entry['meaning_ar'], *entry['examples_ar'], *entry['grammar'], entry['usage_note_ar']]:
                    self.assertEqual(s, unicodedata.normalize('NFC', s))
                    self.assertNotRegex(s, r'[\u0400-\u04ff]')
