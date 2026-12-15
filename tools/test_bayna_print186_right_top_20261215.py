import json
import unittest
import unicodedata
from pathlib import Path


class Print186RightTopTest(unittest.TestCase):
    def test_preserve_textbook_links_and_printed_boundaries(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        def row(unit, date, tail):
            file = d/f'entries_bayna_textbook_v3u{unit}_{date}.json'
            return next(e for e in json.loads(file.read_text())['entries'] if e['id'] == f'bayna_textbook_v3u{unit}_{tail}')
        bad, affair, affairs, will = [row(*x) for x in [('11','20261210','031'),('08','20261210','032'),('15','20261208','012'),('16','20261208','035')]]
        self.assertEqual([(e['source_provenance']['printed_page'], e['source_provenance']['pdf_page']) for e in [bad,affair,affairs,will]], [(186,190)]*4)
        self.assertEqual([e['book_references'][0]['printed_glossary_position'] for e in [bad,affair,affairs,will]], [31,32,12,35])
        self.assertIn(n('يُمْنٌ'), bad['antonyms'][0])
        self.assertEqual(affair['examples_ar'][5], n('لِكُلِّ امْرِئٍ مِنْهُمْ يَوْمَئِذٍ شَأْنٌ يُغْنِيهِ'))
        self.assertEqual(affairs['source_provenance']['cross_reference'], n('شَأْنٌ'))
        self.assertEqual(will['examples_ar'][0], n('يَهَبُ لِمَنْ يَشَاءُ إِنَاثًا وَيَهَبُ لِمَنْ يَشَاءُ الذُّكُورَ'))
