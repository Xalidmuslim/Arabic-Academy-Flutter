import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1] / 'assets/data'


class Topic4LessonOrdinals(unittest.TestCase):
    def test_existing_ordinals_have_lesson_witness_not_index_position(self):
        cards = {e['id']:e for unit in (3,6) for e in json.loads(
            (ROOT / f'entries_bayna_textbook_v1u{unit}_20261209.json').read_text())['entries']}
        expected = (
            ('bayna_textbook_v1u3_020',56,111,{3,5,6},'أَسْتَيْقِظُ السَّاعَةَ الْخَامِسَةَ.','printed_textbook_example'),
            ('bayna_textbook_v1u6_014',57,115,{3,6},'أَذْهَبُ السَّاعَةَ السَّادِسَةَ.','editorial_example_i3rab_reviewed'),
            ('bayna_textbook_v1u6_020',58,118,{6},'أَذْهَبُ السَّاعَةَ الْعَاشِرَةَ.','textbook_source_example'),
        )
        for wid, idx, pdf, previous, sample, example_source in expected:
            with self.subTest(id=wid):
                e = cards[wid]
                r, = (r for r in e['book_references'] if r['book']==1 and r['chapter']==4)
                self.assertEqual((r['part'],r['index'],r['printed_lesson_page'],r['pdf_lesson_page']),
                                 (1,idx,pdf-22,pdf))
                self.assertEqual(r['source_type'],'print_textbook_lesson_word')
                self.assertFalse(any('glossary' in k for k in r))
                other_topics = {q['chapter'] for q in e['book_references']
                                if q['book'] == 1 and q != r}
                self.assertTrue(previous <= other_topics)
                study, = (q for q in e['book_references']
                          if q['book'] == 1 and q['chapter'] == 7)
                self.assertEqual(study['source_type'], 'print_textbook_lesson_word')
                self.assertEqual(study['pdf_lesson_page'], 193)
                self.assertEqual(e['example_evidence'][e['examples_ar'].index(normalize('NFC',sample))],example_source)
                self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
                for s in (*e['examples_ar'],*e['grammar'],*e['additional_meanings_ar'],e['meaning_ar'],e['usage_note_ar']):
                    self.assertEqual(normalize('NFC',s),s)
                    self.assertNotRegex(s,r'[А-Яа-яЁё]')
        transcript, = (r for r in cards['bayna_textbook_v1u6_020']['book_references']
                       if r['book'] == 1 and r['chapter'] == 4)
        self.assertEqual(transcript['pdf_transcript_page'], 273)
        self.assertNotIn('source_provenance',cards['bayna_textbook_v1u6_014'])
