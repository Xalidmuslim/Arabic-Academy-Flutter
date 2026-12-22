import json
import re
import unittest
import unicodedata as u
from pathlib import Path

D = Path('assets/data')
n = lambda s: u.normalize('NFC', s)
BOOK = 'https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page='
SCAN = 'https://archive.org/download/12383/12383.pdf#page='

class WorkCardsTenToSeventeen(unittest.TestCase):
    def setUp(self):
        self.rows = {e['id']: e for e in json.loads((D/'entries.json').read_text())['entries']}
    def test_scoped_index_and_scan_sources(self):
        specs = [
            (10,'l1u8_016',210,214),(11,'l1u8_005',210,214),
            (12,'l1u7_019',217,214),(13,'demo_new0',218,212),
            (14,'l1u8_010',220,216),(15,'demo7',217,235),
            (16,'l1u8_007',223,214),(17,'l1u8_018',224,214)]
        for position, ident, scan, lesson in specs:
            row = self.rows[ident]
            ref = next(x for x in row['book_references'] if x.get('book')==1 and x.get('chapter')==8 and x.get('printed_glossary_position')==position)
            self.assertEqual(ref['pdf_lesson_page'], lesson)
            self.assertIn(BOOK+str(lesson),row['sources'])
            self.assertIn(SCAN+str(scan),row['sources'])
            self.assertEqual(row['source_provenance']['pdf_page'],scan)
            self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
            for k in ('meaning_ar','additional_meanings_ar','usage_note_ar','grammar','examples_ar','synonyms','antonyms'):
                val = row.get(k,[])
                if isinstance(val,str): val=[val]
                for s in val:
                    self.assertEqual(s,n(s))
                    self.assertIsNone(re.search(r'[А-Яа-яЁё]',s))
    def test_meaning_distinctions_and_forms(self):
        self.assertEqual(len(self.rows['l1u8_016']['additional_meanings_ar']),1)
        self.assertTrue(any(n('صَيْدَلَانِيٌّ') in s for s in self.rows['l1u8_005']['synonyms']))
        self.assertTrue(any(n('عَادَةٌ') in s or n('الْعَادَةُ') in s for s in self.rows['l1u7_019']['additional_meanings_ar']))
        self.assertTrue(any(n('شَرَارَةٌ') in s for s in self.rows['l1u8_010']['additional_meanings_ar']))
        self.assertTrue(any(n('التَّبَخُّرِ') in s for s in self.rows['l1u8_007']['additional_meanings_ar']))
        self.assertEqual(len(self.rows['l1u8_018']['additional_meanings_ar']),1)
    def test_student_plural_not_counted_twice(self):
        plural = next(x for x in json.loads((D/'entries_bayna_print217_right_top_20261215.json').read_text())['entries'] if x['id']=='bayna_print217_20261215_269')
        self.assertIn(SCAN+'221',plural['sources'])
        self.assertFalse(any(x.get('book')==1 and x.get('chapter')==8 and x.get('printed_glossary_position')==15 for x in plural['book_references']))
        self.assertTrue(any(n('طُلَّابٌ') in s for s in self.rows['demo7']['grammar']))
