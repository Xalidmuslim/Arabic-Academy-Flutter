import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT = 'entries_bayna_print234_left_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, id):
    return next(e for e in read(name)['entries'] if e['id'] == id)


class Print234Left(unittest.TestCase):
    def test_exact_printed_sequence_and_homographs(self):
        batch = read(PRINT)
        self.assertIn(PRINT,json.dumps(read('corpus_manifest.json'),ensure_ascii=False))
        self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_segment']),(234,239,'left'))
        self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,[
            'عُظَمَاءُ','عَظَمَةٌ','عَفَّ','عَفَافٌ','عَفَرَ','عَفِنَ','عَفِيفٌ','عَقَائِدُ','عَقَائِقُ'])))
        self.assertEqual(batch['entries'][-2]['source_provenance']['cross_reference'],n('عَقِيدَةٌ'))
        self.assertEqual(batch['entries'][-1]['source_provenance']['cross_reference'],n('عَقِيقَةٌ'))
        self.assertEqual(batch['entries'][2]['example_evidence'][0],'printed_quran_excerpt_derivative')

    def test_quote_boundaries_and_original_ids(self):
        bone=card('entries_nouns_health_20261025.json','ind_noun_health_20261025_061')
        self.assertEqual(bone['example_evidence'][1],'printed_quran_excerpt')
        self.assertTrue(bone['examples_ar'][1].endswith(n('أَوْ مَا اخْتَلَطَ بِعَظْمٍ')))
        great=card('entries_bayna_textbook_v2u13_20261210.json','bayna_textbook_v2u13_026')
        self.assertEqual(great['source_provenance']['parallel_quran_references'],['2:7','3:176'])
        self.assertNotIn('quran_reference',great['source_provenance'])
        pardon=card('entries.json','l1u5_033')
        self.assertEqual(pardon['examples_ar'][:2],list(map(n,['عَفَا اللَّهُ عَنْكَ لِمَ أَذِنْتَ لَهُمْ','فَمَنْ عَفَا وَأَصْلَحَ فَأَجْرُهُ عَلَى اللَّهِ'])))
        self.assertEqual(pardon['example_evidence'][:2],['printed_quran_excerpt']*2)
