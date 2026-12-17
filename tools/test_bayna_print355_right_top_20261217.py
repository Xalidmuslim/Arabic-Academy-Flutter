import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print355RightTop(unittest.TestCase):
    def test_exact_printed_new_heads_and_examples(self):
        a,b,c=rows('entries_bayna_print355_right_top_20261217.json')
        self.assertEqual([a['arabic'],b['arabic'],c['arabic']],list(map(n,['نَزِيفٌ','نَزِيلٌ','نَزِيهٌ'])))
        self.assertIn(n('إِيقَافِ النَّزِيفِ'),a['examples_ar'][0])
        self.assertIn(n('نُزَلَاءُ'),b['grammar'][0])
        self.assertIn(n('نُزَهَاءُ'),c['grammar'][0])
        self.assertIn(n('حُكْمًا نَزِيهًا'),c['examples_ar'][1])
        for x in (a,b,c):
            self.assertEqual((x['source_provenance']['printed_page'],x['source_provenance']['pdf_page']),(355,358))
    def test_descent_preserves_revelation_meaning_and_course_id(self):
        a=next(e for e in rows('entries_bayna_textbook_v3u01_20261210.json') if e['id']=='bayna_textbook_v3u01_038')
        self.assertIn(n('الْمُسْتَمِرُّ'),a['examples_ar'][0])
        self.assertTrue(any(n('نُزُولِ الْقُرْآنِ') in x for x in a['additional_meanings_ar']))
        self.assertEqual(a['example_evidence'][:2],['printed_source_example']*2)
        self.assertTrue(a['book_references'])
