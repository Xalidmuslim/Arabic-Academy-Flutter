import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]
n=lambda s:normalize('NFC',s)

class Topic5FirstDialogue(unittest.TestCase):
    def test_existing_index_links_and_source_examples(self):
        rows={r['id']:r for r in json.loads((ROOT/'assets/data/entries.json').read_text())['entries']}
        for ident,position,page,example in (
            ('l1u5_008',1,10,'آكُلُ الْأَرُزَّ وَالْخُبْزَ.'),
            ('l1u5_025',2,27,'آكُلُ ثَلَاثَ وَجَبَاتٍ.'),
        ):
            with self.subTest(id=ident):
                card=rows[ident]
                refs=[ref for ref in card['book_references'] if (ref['book'],ref['chapter'])==(1,5)]
                ref,=(ref for ref in refs if ref['source_type']=='print_textbook_index_position')
                self.assertEqual(ref['printed_glossary_position'],position)
                self.assertEqual((ref['verified_textbook_lesson_page'],ref['verified_textbook_pdf_page']),(110,132))
                self.assertEqual(card['source_provenance']['printed_page'],page)
                self.assertEqual(len(card['example_evidence']),len(card['examples_ar']))
                self.assertEqual(card['example_evidence'][card['examples_ar'].index(n(example))],'printed_textbook_example')
                for t in (card['meaning_ar'],card['usage_note_ar'],*card['grammar'],*card['examples_ar']):
                    self.assertEqual(t,n(t))
                    self.assertNotRegex(t,'[А-Яа-яЁё]')
        self.assertEqual(rows['l1u5_025']['example_evidence'][:4],[
            'printed_hadith_excerpt','printed_source_example','printed_quran_excerpt','printed_quran_excerpt'])
