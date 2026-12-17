import json
from pathlib import Path
import unittest
from unicodedata import normalize

DATA=Path(__file__).resolve().parents[1]/'assets/data'


class Print365RightTail(unittest.TestCase):
    def test_competing_analyses_preserve_print_and_quranic_excerpt(self):
        f=DATA/'entries_bayna_print365_right_tail_20261217.json'
        a,b,c=json.loads(f.read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c)],
                         [normalize('NFC',x) for x in ('هَائِمٌ','هَابَ','هَاتِ')])
        self.assertEqual(len(a['examples_ar']),3)
        self.assertIn(normalize('NFC','اسْمُ فِعْلِ أَمْرٍ'),c['grammar'][0])
        self.assertIn(normalize('NFC','فِعْلَ أَمْرٍ جَامِدًا'),c['grammar'][0])
        self.assertEqual(c['source_provenance']['quran_reference'],'2:111')
        self.assertEqual(c['example_evidence'][1],'printed_quran_excerpt')

    def test_phone_entry_continues_across_columns_without_losing_id(self):
        rows=json.loads((DATA/'entries_bayna_textbook_v2u09_20261210.json').read_text())['entries']
        card=next(x for x in rows if x['id']=='bayna_textbook_v2u09_066')
        self.assertTrue(card['book_references'])
        self.assertEqual(card['source_provenance']['print_continuation_column'],'left')
        self.assertEqual(card['examples_ar'][0],
                         normalize('NFC','أَيْقَظَنِي صَوْتُ الْهَاتِفِ فِي مُنْتَصَفِ اللَّيْلِ.'))
        self.assertEqual(card['example_evidence'][0],'printed_source_example')
