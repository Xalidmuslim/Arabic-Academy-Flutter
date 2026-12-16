import json
import unicodedata
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets' / 'data'

def read(name):
    return json.loads((D / name).read_text())

def n(text):
    return unicodedata.normalize("NFC", text)

class PrintedPage324RightTail(unittest.TestCase):
    def test_new_heads_and_hadith_boundary(self):
        file = 'entries_bayna_print324_right_tail_20261217.json'
        self.assertIn('assets/data/' + file, read('corpus_manifest.json')['files'])
        rows = read(file)['entries']
        self.assertEqual([x['arabic'] for x in rows], ['مَطَلَ','مَطْلَبٌ','مُطْلَقٌ'])
        self.assertEqual(rows[0]['examples_ar'][1], n('مَطْلُ الْغَنِيِّ ظُلْمٌ'))
        self.assertEqual(rows[0]['example_evidence'][1], 'printed_hadith_excerpt')
        self.assertEqual(rows[0]['source_provenance']['see_also'], 'مَاطَلَ')
        self.assertEqual(len(rows[1]['examples_ar']), 5)
        self.assertIn('غَايَةٌ', rows[1]['additional_meanings_ar'][0])

    def test_adjectives_keep_ids_and_print_boundaries(self):
        x = next(x for x in read('entries_adjectives_context_20261025.json')['entries'] if x['id']=='ind_adjective_context_20261025_110')
        self.assertEqual(x['examples_ar'][2], n('ضَعُفَ الطَّالِبُ وَالْمَطْلُوبُ'))
        self.assertEqual(x['source_provenance']['quran_reference'], '22:73')
        self.assertEqual(x['example_evidence'], ['printed_source_example','printed_source_example','printed_quran_excerpt','editorial_example_i3rab_reviewed','editorial_example_i3rab_reviewed'])
        x = next(x for x in read('entries_adjectives_character_20261025.json')['entries'] if x['id']=='ind_adjective_character_20261025_053')
        self.assertEqual(x['examples_ar'][1], n('أَنَا غَيْرُ مُطْمَئِنٍّ لِمَا أَرَاهُ فِي الْعَالَمِ مِنْ ظُلْمٍ.'))
        self.assertEqual(x['source_provenance']['quran_reference'], '16:112')
        self.assertEqual(x['source_provenance']['example_continuation_column'], 'left')
        self.assertEqual(x['examples_ar'][2], n('وَضَرَبَ اللَّهُ مَثَلًا قَرْيَةً كَانَتْ آمِنَةً مُطْمَئِنَّةً'))
