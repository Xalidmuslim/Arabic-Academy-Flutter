"""Printed page 216 tail: child senses, stable IDs and exact Quran witnesses."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print216LeftTailTest(unittest.TestCase):
    def test_scoped_restored_id_and_existing_cards(self):
        chunk='entries_bayna_print216_left_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        verb=get(chunk,'bayna_print216_20261215_264')
        self.assertEqual(verb['arabic'],n('طَفِقَ'))
        self.assertIn(n('يَطْفَقُ'),verb['grammar'][0])
        self.assertIn(n('يَطْفِقُ'),verb['grammar'][0])
        self.assertEqual(verb['source_provenance']['printed_masdar'],n('طَفْقًا'))
        self.assertIn(n('طَفَقًا'),verb['grammar'][0])
        self.assertEqual(verb['source_provenance']['quran_reference'],'38:33')
        self.assertTrue(verb['examples_ar'][1].endswith(n('وَالْأَعْنَاقِ﴾')))
        child=get('entries.json','l1u8_010')
        youth=get('entries_nouns_community_20261025.json','ind_noun_community_20261026_194')
        guest=get('entries_bayna_textbook_v3u08_20261210.json','bayna_textbook_v3u08_039')
        self.assertEqual([x['arabic'] for x in (child,youth,guest)],list(map(n,['طِفْلٌ','طُفُولَةٌ','طُفَيْلِيٌّ'])))
        self.assertTrue(child['examples_ar'][0].endswith(n('الَّذِينَ مِنْ قَبْلِهِمْ﴾')))
        self.assertEqual(child['source_provenance']['quran_reference'],'24:59')
        for row in (verb,child,youth,guest):
            p=row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(216,220,'left'))
            self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
        self.assertEqual(guest['book_references'][0]['printed_glossary_position'],39)
