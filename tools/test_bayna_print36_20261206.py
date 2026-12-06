"""Printed p. 36: distinguish revelation, neck vessels and deposit."""
import json
from pathlib import Path
import unicodedata
import unittest


class Print36Test(unittest.TestCase):
    def test_right_start(self):
        manifest=json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads(Path(f).read_text())['entries']]
        targets=[('أَوْحَى',3,None),('أَوْدَاجٌ',0,'وَدَجٌ'),('أَوْدَعَ',2,None)]
        for n,(word,printed,xref) in enumerate(targets,1):
            with self.subTest(word=word):
                match=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in match],[f'bayna_print36_20261206_{n:03}'])
                a=match[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(36,40))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),printed)
                self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
                for s in a['examples_ar'] + [a['usage_note_ar']]:
                    self.assertEqual(s,unicodedata.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')
        wahey=next(e for e in rows if e['arabic']=='أَوْحَى')
        self.assertTrue(wahey['examples_ar'][0].endswith('مِنَ الْجِبَالِ بُيُوتًا﴾'))
        self.assertTrue(wahey['examples_ar'][1].endswith('بُكْرَةً وَعَشِيًّا﴾'))
        self.assertEqual(wahey['examples_ar'][2],'﴿فَأَوْحَى إِلَى عَبْدِهِ مَا أَوْحَى﴾')
