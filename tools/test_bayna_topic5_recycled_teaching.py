import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
E='entries.json'
CASES=(
 ('entries_bayna_print37_20261206.json','bayna_print37_20261206_008',139,67,'الْأَوَّل','ordinal_matching_exercise',41),
 ('entries_bayna_textbook_v1u4_20261209.json','bayna_textbook_v1u4_010',139,68,'الثَّانِي','ordinal_matching_exercise',100),
 (E,'l1u3_040',138,69,'يَنَام','antonym_matching_exercise',353),
 (E,'l1u4_012',138,70,'يَسْتَيْقِظ','antonym_matching_exercise',53),
)

class Topic5RecycledTeaching(unittest.TestCase):
    def test_exact_printed_forms_link_to_reviewed_cards_without_second_index_position(self):
        for file,key,pdf,order,label,kind,dict_pdf in CASES:
            with self.subTest(id=key):
                row,=(r for r in json.loads((ROOT/file).read_text())['entries'] if r['id']==key)
                ref,=(r for r in row['book_references'] if (r['book'],r['chapter'],r.get('source_type'))==(1,5,'print_textbook_lesson_word'))
                self.assertEqual((ref['index'],ref['printed_lesson_page'],ref['pdf_lesson_page']),(order,pdf-22,pdf))
                self.assertEqual(ref['printed_headword'],normalize('NFC',label))
                self.assertEqual(ref['verified_textbook_witness_type'],kind)
                self.assertNotIn('printed_glossary_position',ref)
                self.assertEqual(row['source_provenance']['pdf_page'],dict_pdf)
                self.assertTrue(any(r['chapter']==4 and r.get('printed_glossary_position') for r in row['book_references']))
                self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
                for t in (row['usage_note_ar'],*row['grammar'],*row['examples_ar']):
                    self.assertEqual(t,normalize('NFC',t))
                    self.assertNotRegex(t,'[А-Яа-яЁё]')
