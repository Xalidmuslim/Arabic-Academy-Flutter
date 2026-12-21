import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
U1='entries_bayna_textbook_v1u1_20261208.json'
U3='entries_bayna_textbook_v1u3_20261209.json'
CASES=(
 ('entries.json','l1u5_035',142,64,'بَعْضٌ','بَعْضَ السَّمَكِ مِنْ فَضْلِكَ.'),
 (U1,'bayna_textbook_v1u1_037',138,65,'نَعَمْ','نَعَمْ، أَنَا جَوْعَانُ جِدًّا.'),
 (U3,'bayna_textbook_v1u3_033',147,66,'شُكْرًا','شُكْرًا.'),
)

class Topic5ActualLessonWords(unittest.TestCase):
    def test_existing_cards_gain_real_lesson_evidence_without_fake_index(self):
        for file,key,pdf,order,word,example in CASES:
            with self.subTest(id=key):
                row,=(r for r in json.loads((ROOT/file).read_text())['entries'] if r['id']==key)
                ref,=(r for r in row['book_references'] if (r['book'],r['chapter'],r['source_type'])==(1,5,'print_textbook_lesson_word'))
                self.assertEqual((ref['part'],ref['index'],ref['printed_lesson_page'],ref['pdf_lesson_page']),(1,order,pdf-22,pdf))
                self.assertEqual(row['arabic'],normalize('NFC',word))
                self.assertNotIn('printed_glossary_position',ref)
                i=row['examples_ar'].index(normalize('NFC',example))
                self.assertEqual(row['example_evidence'][i],'printed_textbook_example')
                for t in (row['usage_note_ar'],*row['grammar'],*row['examples_ar']):
                    self.assertEqual(t,normalize('NFC',t))
                    self.assertNotRegex(t,'[А-Яа-яЁё]')
