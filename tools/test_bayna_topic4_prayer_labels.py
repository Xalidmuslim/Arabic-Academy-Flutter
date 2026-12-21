import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1] / 'assets/data/entries.json'


class Topic4PrayerLabels(unittest.TestCase):
    def test_existing_prayer_names_have_scanned_lesson_membership(self):
        cards = {e['id']:e for e in json.loads(ROOT.read_text())['entries']}
        expected = (
            ('l1u6_021',59,119,253,'الْفَجْر'),
            ('l1u6_022',60,119,222,'الظُّهْر'),
            ('l1u6_023',61,119,233,'الْعَصْر'),
            ('l1u6_024',62,119,328,'الْمَغْرِب'),
            ('l1u6_025',63,119,232,'الْعِشَاء'),
            ('l1u3_052',64,119,106,'الْجُمُعَة'),
            ('l1u2_031',65,112,318,'الْمَسْجِد'),
        )
        for wid,i,pdf,entry_page,label in expected:
            with self.subTest(id=wid):
                e=cards[wid]
                r,=(r for r in e['book_references'] if (r['book'],r['chapter'])==(1,4))
                self.assertEqual((r['part'],r['index'],r['printed_lesson_page'],r['pdf_lesson_page']),
                                 (1,i,pdf-22,pdf))
                self.assertEqual(r['source_type'],'print_textbook_lesson_word')
                self.assertEqual(r['printed_headword'],normalize('NFC',label))
                self.assertEqual(e['source_provenance']['printed_page'],entry_page)
                self.assertFalse(any('glossary' in k for k in r))
                self.assertTrue(any(q.get('chapter')!=4 for q in e['book_references']))
                self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
                for s in (*e['examples_ar'],*e['grammar'],*e['additional_meanings_ar'],e['meaning_ar'],e['usage_note_ar']):
                    self.assertEqual(normalize('NFC',s),s)
                    self.assertNotRegex(s,r'[А-Яа-яЁё]')
        self.assertEqual(cards['l1u6_025']['arabic'],'عِشَاءٌ')
        self.assertEqual(cards['l1u5_005']['arabic'],'عَشَاءٌ')
        self.assertEqual(cards['l1u6_021']['example_evidence'][2],'printed_textbook_example')
