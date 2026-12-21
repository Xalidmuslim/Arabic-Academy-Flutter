import json
from pathlib import Path
import unittest
import unicodedata

class TestPage37(unittest.TestCase):
    def test_existing_source_text_and_new_headwords(self):
        manifest = json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        new = 'assets/data/entries_bayna_print37_20261206.json'
        self.assertIn(new, manifest)
        rows = json.loads(Path(new).read_text())['entries']
        self.assertEqual([unicodedata.normalize('NFC', s) for s in (
            'أَوْفَدَ', 'أَوْقَاتٌ', 'أَوْقَدَ', 'أَوْقَفَ', 'أُوقِيَّةٌ', 'أَوْكَارٌ'
        )], [e['arabic'] for e in rows[:6]])
        for i, count in enumerate([1, 0, 2, 3, 0, 0]):
            e = rows[i]
            self.assertEqual((e['source_provenance']['printed_page'], e['source_provenance']['pdf_page']), (37, 41))
            self.assertEqual(e['example_evidence'].count('printed_source_example'), count)
            self.assertEqual(len(e['example_evidence']), len(e['examples_ar']))
        self.assertEqual(rows[1]['source_provenance']['cross_reference'], 'وَقْتٌ')
        self.assertEqual(rows[5]['source_provenance']['cross_reference'], 'وَكْرٌ')
        self.assertIn('أَطْفَأَهَا', rows[2]['examples_ar'][1])
        self.assertEqual(len(rows[3]['additional_meanings_ar']), 2)
        self.assertTrue(all('أَوْغَرَ' != e['arabic'] for e in rows))

    def test_left_column_and_cross_page_continuation(self):
        rows = json.loads(Path('assets/data/entries_bayna_print37_20261206.json').read_text())['entries']
        self.assertEqual(len(rows), 19)
        self.assertEqual(len({e['id'] for e in rows}), 19)
        self.assertEqual(len({e['arabic'] for e in rows}), 19)
        by_word = {e['arabic']: e for e in rows}
        nfc = lambda s: unicodedata.normalize('NFC', s)
        self.assertIn('أَحَقُّ', by_word[nfc('أَوْلَى')]['meaning_ar'])
        self.assertEqual(by_word['أُولَى']['source_provenance']['cross_reference'], nfc('أَوَّلُ'))
        self.assertEqual(by_word['آوِنَةٌ']['source_provenance']['cross_reference'], 'أَوَانٌ')
        self.assertEqual(
            {e['arabic'] for e in rows if e['visual_verification']['status'].endswith('_partial')},
            {'أَوْكَى', 'أَوْلَمَ'},
        )
        self.assertNotIn(nfc('أَيٌّ'), by_word)
        legacy = json.loads(Path('assets/data/entries.json').read_text())['entries']
        q = next(e for e in legacy if e['id'] == 'l1u3_044')
        self.assertEqual(q['book_reference']['source_type'], 'independent_secondary_unit_glossary')
        self.assertEqual(q['source_provenance']['continued_on_printed_page'], 38)
        self.assertEqual(q['source_provenance']['continued_on_pdf_page'], 42)
        self.assertEqual(len(q['examples_ar']), len(q['example_evidence']))
        witness, = (r for r in q['book_references']
                    if (r['book'], r['chapter'], r.get('pdf_lesson_page')) == (1, 3, 89))
        self.assertEqual((witness['source_type'], witness['printed_lesson_page'],
                          witness['pdf_lesson_page'], witness['printed_headword']),
                         ('print_textbook_lesson_word', 67, 89, 'أَيِّ'))
        self.assertNotIn('printed_glossary_position', witness)
        self.assertIn(nfc('الظَّرْفِيَّةِ'), q['usage_note_ar'])
        examples = dict(zip(q['examples_ar'], q['example_evidence']))
        self.assertEqual(examples[nfc('فِي أَيِّ دَوْرٍ الشَّقَّةُ؟')], 'printed_textbook_example')
        self.assertEqual(examples[nfc('مِنْ أَيِّ بَلَدٍ سَلْمَانُ؟')], 'printed_textbook_example')
        self.assertIn('عَلَيَّ', q['examples_ar'][3])
