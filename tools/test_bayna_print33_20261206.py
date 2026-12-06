"""Printed p. 33 headwords, example boundaries and lemma/article provenance."""
import unittest
import unicodedata as ud
import json
from pathlib import Path

class Print33Test(unittest.TestCase):
    def test_top_right(self):
        files=json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        self.assertEqual(files.count('assets/data/entries_bayna_print33_20261206.json'),1)
        rows=[e for f in files for e in json.loads(Path(f).read_text())['entries']]
        for i,w,printed,last in [(1,'إِنْذَارٌ',1,''),(2,'آنَذَاكَ',1,''),(3,'أَنْذَرَ',2,'يَأْتِيهِمُ الْعَذَابُ﴾'),(4,'أَنْزَلَ',2,'مِنْهُ آيَاتٌ مُحْكَمَاتٌ﴾')]:
            with self.subTest(word=w):
                matched=[e for e in rows if e['arabic']==w]
                self.assertEqual([e['id'] for e in matched],[f'bayna_print33_20261206_{i:03}'])
                a=matched[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(33,37))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),printed)
                self.assertEqual(len(a['example_evidence']),len(a['examples_ar']))
                if last:self.assertTrue(a['examples_ar'][printed-1].endswith(last))
                for s in [a['arabic'],a['meaning_ar'],*a['examples_ar'],*a['grammar'],a['usage_note_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')
