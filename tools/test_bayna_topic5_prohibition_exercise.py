import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
CASES=(
 ('l1u4_017',71,'يَغْسِلُ الْمَلَابِسَ.','يَغْسِلُ',251,'لَا تَغْسِلِ الْمَلَابِسَ.'),
 ('l1u4_016',72,'يَكْنُسُ الْغُرْفَةَ.','يَكْنُسُ',292,'لَا تَكْنُسِ الْغُرْفَةَ.'),
 ('demo31',73,'يَقْرَأُ الصَّحِيفَةَ.','يَقْرَأُ',273,'لَا تَقْرَأِ الصَّحِيفَةَ.'),
 ('l1u3_033',74,'يُشَاهِدُ التِّلْفَازَ.','يُشَاهِدُ',191,'لَا تُشَاهِدِ التِّلْفَازَ.'),
)

class Topic5ProhibitionExercise(unittest.TestCase):
    def test_existing_verb_cards_distinguish_printed_input_and_editorial_prohibition(self):
        rows={r['id']:r for r in json.loads((ROOT/'entries.json').read_text())['entries']}
        for key,order,printed,form,pdf,answer in CASES:
            with self.subTest(id=key):
                row=rows[key]
                ref,=(r for r in row['book_references'] if (r['book'],r['chapter'],r.get('source_type'))==(1,5,'print_textbook_lesson_word'))
                self.assertEqual((ref['index'],ref['printed_lesson_page'],ref['pdf_lesson_page']),(order,119,141))
                self.assertEqual(ref['printed_headword'],normalize('NFC',form))
                self.assertEqual(ref['verified_lesson_phrase'],normalize('NFC',printed))
                self.assertEqual(ref['verified_textbook_witness_type'],'pictured_verb_transformation_exercise')
                self.assertNotIn('printed_glossary_position',ref)
                self.assertEqual(row['source_provenance']['pdf_page'],pdf)
                self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
                for example,kind in ((printed,'printed_textbook_example'),(answer,'editorial_example_i3rab_reviewed')):
                    self.assertEqual(row['example_evidence'][row['examples_ar'].index(normalize('NFC',example))],kind)
                for t in (row['usage_note_ar'],*row['grammar'],*row['examples_ar']):
                    self.assertEqual(t,normalize('NFC',t))
                    self.assertNotRegex(t,'[А-Яа-яЁё]')
