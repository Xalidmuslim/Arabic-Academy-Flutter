import json
import re
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data'
SPECS = (
    ('entries_bayna_print32_20261206', 'bayna_print32_20261206_013', 'أَنْتِ', 273, 32, 36, 'وَمَاذَا تَفْعَلِينَ أَنْتِ؟', None),
    ('entries_bayna_textbook_v1u1_20261208', 'bayna_textbook_v1u1_037', 'نَعَمْ', 273, 358, 361, 'نَعَمْ، أَذْهَبُ بِالْحَافِلَةِ.', None),
    ('entries', 'l1u4_005', 'الْعُطْلَةِ', 121, 234, 239, 'مَتَى تَسْتَيْقِظُ يَوْمَ الْعُطْلَةِ؟', 5),
    ('entries', 'l1u4_028', 'هَلْ', 121, 370, 373, 'هَلْ تَنَامُ بَعْدَ الصَّلَاةِ؟', 28),
    ('entries', 'l1u4_029', 'مَاذَا', 121, 299, 302, 'مَاذَا تَفْعَلُ يَوْمَ الْعُطْلَةِ؟', 29),
    ('entries', 'l1u4_033', 'إِلَى', 123, 28, 32, 'يَذْهَبُ إِلَى الْمَدْرَسَةِ السَّاعَةَ الثَّامِنَةَ.', 33),
)

class Topic4Listening(unittest.TestCase):
    def test_existing_cards_linked_to_exact_lesson_forms_without_mislabeling_legacy(self):
        files = {f: {e['id']: e for e in json.loads((ROOT / (f+'.json')).read_text())['entries']}
                 for f in {i[0] for i in SPECS}}
        for n, (f, wid, form, pdf, dic_print, dic_pdf, example, old_index) in enumerate(SPECS, 88):
            with self.subTest(id=wid):
                e = files[f][wid]
                refs = [r for r in e['book_references'] if (r['book'], r['chapter']) == (1, 4)]
                new, = (r for r in refs if r['source_type'] == 'print_textbook_lesson_word')
                self.assertEqual((new['part'], new['index'], new['printed_lesson_page'], new['pdf_lesson_page']),
                                 (1, n, pdf-22, pdf))
                self.assertEqual(new['printed_headword'], normalize('NFC', form))
                self.assertNotIn('printed_glossary_position', new)
                if old_index:
                    self.assertTrue(any(r['source_type'] == 'independent_secondary_unit_glossary'
                                        and r['index'] == old_index for r in refs))
                p = e['source_provenance']
                self.assertEqual((p['printed_page'], p['pdf_page']), (dic_print, dic_pdf))
                self.assertEqual(len(e['examples_ar']), len(e['example_evidence']))
                self.assertEqual(e['example_evidence'][e['examples_ar'].index(normalize('NFC', example))],
                                 'printed_textbook_example')
                for t in (e['meaning_ar'], e['usage_note_ar'], *e['grammar'], *e['examples_ar'],
                          *e['additional_meanings_ar'], *e['synonyms'], *e['antonyms']):
                    self.assertEqual(t, normalize('NFC', t))
                    self.assertFalse(re.search('[А-Яа-яЁё]', t))
