import json
from pathlib import Path
import unittest
from unicodedata import normalize

DATA=Path(__file__).resolve().parents[1]/'assets/data'


class Print365RightTop(unittest.TestCase):
    def test_two_suffixes_are_distinct_from_each_other(self):
        f=DATA/'entries_bayna_print365_right_top_20261217.json'
        a,b,c,d=json.loads(f.read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c,d)],
                         [normalize('NFC',x) for x in ('هُ','هَا','هَؤُلَاءِ','هَائِلٌ')])
        self.assertEqual(a['source_provenance']['printed_headword'],'هـ (الغائب)')
        self.assertEqual(b['source_provenance']['printed_headword'],'ها (الغائبة)')
        self.assertEqual(c['source_provenance']['quran_reference'],'11:78')
        self.assertEqual(c['example_evidence'][1],'printed_quran_excerpt')
        self.assertTrue(c['examples_ar'][1].endswith(normalize('NFC','هُنَّ أَطْهَرُ لَكُمْ')))
        self.assertTrue(all(not x['book_references'] for x in (a,b,c,d)))
