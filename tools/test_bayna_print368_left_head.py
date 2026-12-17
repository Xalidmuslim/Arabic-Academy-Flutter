import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'
def rows(fn): return json.loads((D/fn).read_text())['entries']

class Print368LeftHead(unittest.TestCase):
    def test_demonstratives_keep_ids_and_source_spans(self):
        for key, word, ref in [('level1_topic1_048','هَذَا','38:53'),('level1_topic1_049','هَذِهِ','7:73')]:
            e = next(a for a in rows('entries.json') if a['id']==key)
            p=e['source_provenance']
            self.assertEqual(e['arabic'],word)
            self.assertEqual(p['quran_reference'],ref)
            self.assertEqual(p['printed_page'],368)
            self.assertEqual(p['pdf_page'],371)
            if ref=='38:53':
                self.assertEqual((p['print_column'],p['continuation_print_column']),('right','left'))
                self.assertEqual(e['example_evidence'][1],'printed_quran_full_verse')
            else:
                self.assertEqual(p['parallel_quran_reference'],'11:64')
                self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')

    def test_hedhara_and_hadhya_are_not_confused_with_hadara_or_hada(self):
        edit, chatter, delirious=rows('entries_bayna_print368_left_head_20261217.json')
        self.assertEqual([x['arabic'] for x in (edit,chatter,delirious)],[normalize('NFC',x) for x in ('هَذَّبَ','هَذَرَ','هَذَى')])
        self.assertIn('يَهْذِرُ',chatter['grammar'][0])
        self.assertIn('يَهْذُرُ',chatter['grammar'][0])
        self.assertIn('يَهْذِي',delirious['grammar'][0])
