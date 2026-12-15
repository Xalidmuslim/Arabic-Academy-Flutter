"""Printed p. 225 right end: verb/adjective and family support."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):return json.loads((D/f).read_text())
class Print225RightTailTest(unittest.TestCase):
    def test_scoped_restored_heads_and_primary_source_passages(self):
        chunk='entries_bayna_print225_right_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(225,230,'right'))
        rows=obj['entries']
        self.assertEqual([x['arabic'] for x in rows],list(map(n,['عَاقَرَ','عَاقِرٌ','عَالَ'])))
        self.assertEqual([x['id'] for x in rows],[f'bayna_print225_20261215_{j}' for j in range(331,334)])
        self.assertEqual(rows[1]['examples_ar'][0],n('وَكَانَتِ امْرَأَتِي عَاقِرًا فَهَبْ لِي مِنْ لَدُنْكَ وَلِيًّا'))
        self.assertEqual(rows[2]['examples_ar'][0],n('وَابْدَأْ بِمَنْ تَعُولُ'))
        self.assertIn('https://sunnah.com/bukhari:1426',rows[2]['sources'])
        wise=next(x for x in data('entries_bayna_textbook_v4u03_20261211.json')['entries'] if x['id']=='bayna_textbook_v4u03_040')
        self.assertTrue(wise['book_references'])
        self.assertIn(n('إِلَى التَّهْلُكَةِ'),wise['examples_ar'][0])
