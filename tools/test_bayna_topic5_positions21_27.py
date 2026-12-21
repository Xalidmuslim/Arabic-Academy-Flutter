import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
U='entries_bayna_textbook_v1u5_20261209.json'
E='entries.json'
CASES=(
 (E,'l1u5_023',21,138,186,'antonym_exercise'),
 (E,'l1u5_016',22,134,191,'dialogue_example'),
 (U,'bayna_textbook_v1u5_023',23,134,193,'dialogue_example'),
 (E,'l1u5_031',24,135,194,'illustrated_label'),
 (E,'l1u5_020',25,137,215,'illustrated_label'),
 (U,'bayna_textbook_v1u5_026',26,134,219,'dialogue_example'),
 (E,'l1u5_028',27,134,221,'dialogue_example'),
)

class Topic5Positions21To27(unittest.TestCase):
    def test_scoped_textbook_evidence_and_existing_ids(self):
        for file,key,pos,page,pdf,kind in CASES:
            with self.subTest(id=key):
                row,=(r for r in json.loads((ROOT/file).read_text())['entries'] if r['id']==key)
                ref,=(r for r in row['book_references'] if (r['book'],r.get('part'),r['chapter'],r.get('printed_glossary_position'))==(1,1,5,pos))
                self.assertEqual((ref['verified_textbook_lesson_page'],ref['verified_textbook_pdf_page']),(page-22,page))
                self.assertEqual(ref['verified_textbook_witness_type'],kind)
                self.assertEqual(row['source_provenance']['pdf_page'],pdf)
                self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
                for t in (row['meaning_ar'],row['usage_note_ar'],*row['grammar'],*row['examples_ar']):
                    self.assertEqual(t,normalize('NFC',t))
                    self.assertNotRegex(t,'[А-Яа-яЁё]')
                if pos==21:
                    self.assertEqual(ref['verified_antonym'],normalize('NFC','نَحِيفٌ'))
                    self.assertTrue(any(x.startswith(normalize('NFC','نَحِيفٌ')) for x in row['antonyms']))
                if pos==25:
                    self.assertEqual(ref['printed_lesson_label'],normalize('NFC','ضُيُوف'))
                    self.assertEqual(row['arabic'],'ضَيْفٌ')
