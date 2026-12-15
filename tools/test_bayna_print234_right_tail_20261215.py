import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT = 'entries_bayna_print234_right_tail_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, id):
    return next(e for e in read(name)['entries'] if e['id'] == id)


class Print234RightTail(unittest.TestCase):
    def test_exact_printed_heads_and_double_reference(self):
        batch = read(PRINT)
        self.assertIn(PRINT,json.dumps(read('corpus_manifest.json'),ensure_ascii=False))
        self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_segment']),(234,239,'right_tail'))
        self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,['عَطِشَ','عُطُورٌ','عِظَامٌ','عَظُمَ'])))
        self.assertEqual(batch['entries'][2]['source_provenance']['cross_reference'],n('عَظِيمٌ / عَظْمٌ'))
        self.assertEqual(batch['entries'][2]['source_provenance']['evidence_scope'],'standalone_headword_and_cross_reference')
        self.assertEqual(batch['entries'][3]['examples_ar'][0],n('وَتَعْظُمُ فِي عَيْنِ الصَّغِيرِ الصَّغَائِرُ'))
        self.assertEqual(batch['entries'][3]['example_evidence'][0],'printed_poetry_excerpt')

    def test_existing_lesson_links_and_examples(self):
        for f,id in [('entries.json','l1u4_005'),('entries_nouns_time_planning_20261026.json','editorial_time_20261026_139')]:
            e=card(f,id)
            self.assertEqual(e['arabic'],n('عُطْلَةٌ'))
            self.assertEqual(e['examples_ar'][:2],list(map(n,['سَافَرَ فِي عُطْلَةِ نِهَايَةِ الْأُسْبُوعِ.','زُرْتُهُ فِي عُطْلَةِ الْعِيدِ.'])))
        sympathy=card('entries_bayna_textbook_v3u13_20261210.json','bayna_textbook_v3u13_046')
        self.assertEqual(sympathy['examples_ar'][0],n('عَطَفَ الشَّيْخُ عَلَى الْيَتِيمِ.'))
        self.assertIn(n('قَسَا عَلَى'),sympathy['antonyms'])
