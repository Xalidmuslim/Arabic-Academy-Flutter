import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print355LeftTop(unittest.TestCase):
    def test_calligraphy_and_uprooting_witnesses_are_distinct(self):
        a,b=rows('entries_bayna_print355_left_top_20261217.json')
        self.assertEqual([a['arabic'],b['arabic']],list(map(n,['نَسْخٌ','نَسَفَ'])))
        self.assertEqual(a['example_evidence'][2],'printed_quran_excerpt_in_calligraphic_illustration')
        self.assertEqual(a['source_provenance']['quran_reference'],'22:78')
        self.assertTrue(b['examples_ar'][0].endswith(n('رَبِّي نَسْفًا')))
        self.assertEqual(b['example_evidence'],['printed_quran_full_verse'])
    def test_copy_and_organize_keep_existing_ids(self):
        a=next(e for e in rows('entries.json') if e['id']=='level1_topic1_045')
        b=next(e for e in rows('entries_level2_13_14.json') if e['id']=='l2u13_027')
        self.assertEqual(a['source_provenance']['quran_reference'],'2:106')
        self.assertTrue(a['book_references'])
        self.assertIn(n('وَاجِبَاتِهِ'),b['examples_ar'][1])
        self.assertIn(n('بِالْكَسْرَةِ'),b['usage_note_ar'])
