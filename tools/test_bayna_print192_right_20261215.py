import json
import unicodedata
import unittest
from pathlib import Path


class Print192RightTest(unittest.TestCase):
    def test_existing_ids_and_distinct_homographs(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print192_right_top_20261215.json'
        self.assertIn(f'assets/data/{f}', json.loads((data / 'corpus_manifest.json').read_text())['files'])
        unkempt, hair, strand, peoples = json.loads((data / f).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (unkempt, hair, strand, peoples)],
                         list(map(n, ['شَعِثَ', 'شَعْرٌ', 'شَعْرَةٌ', 'شُعُوبٌ'])))
        self.assertEqual(unkempt['example_evidence'][1], 'printed_hadith_paraphrase_not_verbatim')
        self.assertEqual(hair['source_provenance']['cross_reference'], n('شَعْرَةٌ'))
        self.assertEqual(peoples['source_provenance']['cross_reference'], n('شَعْبٌ'))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)

        month = row('entries.json', 'l1u7_030')
        self.assertEqual(month['arabic'], n('شَعْبَانُ'))
        branch = row('entries_bayna_textbook_v4u10_20261211.json', 'bayna_textbook_v4u10_024')
        self.assertEqual(branch['examples_ar'][0], n('الْإِيمَانُ بِضْعٌ وَسَبْعُونَ شُعْبَةً.'))
        self.assertEqual(branch['source_provenance']['quran_reference'], '77:30')
        feel = row('entries_bayna_textbook_v1u14_20261209.json', 'bayna_textbook_v1u14_032')
        poetry = row('entries_bayna_textbook_v2u02_20261209.json', 'bayna_textbook_v2u02_028')
        poets = row('entries_bayna_textbook_v3u08_20261210.json', 'bayna_textbook_v3u08_033')
        self.assertEqual(feel['arabic'], n('شَعَرَ'))
        self.assertEqual(poetry['arabic'], n('شِعْرٌ'))
        self.assertEqual(poetry['example_evidence'][1], 'printed_illustration_caption')
        self.assertEqual(poets['source_provenance']['cross_reference'], n('شَاعِرٌ'))
