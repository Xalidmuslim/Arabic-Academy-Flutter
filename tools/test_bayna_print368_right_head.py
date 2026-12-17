import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'
def rows(name):
    return json.loads((D / name).read_text())['entries']

class Print368RightHead(unittest.TestCase):
    def test_demolish_keeps_id_and_marks_parallel_hadith_variants(self):
        x = next(a for a in rows('entries_verbs_social_20261025.json') if a['id']=='editorial_verbs_social_20261025_089')
        self.assertEqual(x['source_provenance']['printed_page'], 368)
        self.assertTrue(x['source_provenance']['hadith_parallel_wording_differs'])
        self.assertIn(normalize('NFC', 'فِي الثَّالِثَةِ'), x['examples_ar'][1])
        self.assertEqual(x['example_evidence'][1],'printed_hadith_quotation_wording_variants_documented')
        self.assertEqual(x['example_evidence'][2],'editorial_example_i3rab_reviewed')

    def test_distinct_rocking_verb_and_hoopoe_with_full_verse(self):
        truce, verb, bird = rows('entries_bayna_print368_right_head_20261217.json')
        self.assertEqual([x['arabic'] for x in (truce,verb,bird)], [normalize('NFC', s) for s in ('هُدْنَةٌ','هَدْهَدَ','هُدْهُدٌ')])
        self.assertEqual(bird['source_provenance']['quran_reference'],'27:20')
        self.assertEqual(bird['example_evidence'],['printed_source_example','printed_quran_full_verse'])
        self.assertTrue(bird['examples_ar'][1].endswith('مِنَ الْغَائِبِينَ'))
        self.assertTrue(all(x['visual_verification']['pdf_page']==371 for x in (truce,verb,bird)))
