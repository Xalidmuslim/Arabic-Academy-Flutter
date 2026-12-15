"""Printed p. 222 is PDF p. 227, after the duplicate printed p. 221."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):return json.loads((D/f).read_text())
class Print222TopTest(unittest.TestCase):
    def test_exact_printed_span_after_pdf_duplicate(self):
        chunk='entries_bayna_print222_right_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(222,227,'right'))
        rows=obj['entries']
        self.assertEqual([(x['arabic'],x['id']) for x in rows],[
            (n('ظَلَعَ'),'bayna_print222_20261215_309'),
            (n('ظِلْفٌ'),'bayna_print222_20261215_310')])
        self.assertIn(n('أَظْلَافٌ'),rows[1]['grammar'][0])
        lesson={x['id']:x for x in data('entries_level3_09_10.json')['entries']}
        verb=lesson['l3u09_029']
        self.assertEqual(verb['source_provenance']['quran_reference'],['65:1','31:13'])
        self.assertEqual(verb['examples_ar'][1],n('وَمَنْ يَتَعَدَّ حُدُودَ اللَّهِ فَقَدْ ظَلَمَ نَفْسَهُ'))
        self.assertEqual(verb['examples_ar'][2],n('إِنَّ الشِّرْكَ لَظُلْمٌ عَظِيمٌ'))
        self.assertEqual(lesson['l3u09_003']['source_provenance']['cross_reference'],n('ظَلَمَ'))
        self.assertTrue(any(x['id']=='l2u14_030' for x in data('entries_level2_13_14.json')['entries']))
