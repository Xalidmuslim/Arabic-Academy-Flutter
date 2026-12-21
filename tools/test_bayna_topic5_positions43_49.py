import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
U='entries_bayna_textbook_v1u5_20261209.json'
E='entries.json'
S='entries_daily_society_20261025.json'
CASES=(
 (U,'bayna_textbook_v1u5_043',43,132,300,'مِئَةٌ'),
 (E,'l1u5_013',44,134,301,'مَاءٌ'),
 (E,'l1u5_019',45,136,301,'مَائِدَةٌ'),
 (E,'l1u13_009',46,134,319,'مُسَافِرٌ'),
 (S,'editorial_daily_society_20261025_009',47,134,None,'مُضِيفٌ'),
 (E,'l1u5_001',48,132,327,'مَطْعَمٌ'),
 (U,'bayna_textbook_v1u5_049',49,136,None,'نَا'),
)
N=lambda s:normalize('NFC',s)

class Topic5Positions43To49(unittest.TestCase):
    def test_textbook_evidence_and_existing_ids(self):
        corpora={f:json.loads((ROOT/f).read_text())['entries'] for f in (E,U,S)}
        for file,key,pos,page,pdf,word in CASES:
            with self.subTest(id=key):
                row,=(r for r in corpora[file] if r['id']==key)
                ref,=(r for r in row['book_references'] if (r['book'],r.get('part'),r['chapter'],r.get('printed_glossary_position'))==(1,1,5,pos))
                self.assertEqual(N(row['arabic']),N(word))
                self.assertEqual((ref['verified_textbook_lesson_page'],ref['verified_textbook_pdf_page']),(page-22,page))
                self.assertEqual(row.get('source_provenance',{}).get('pdf_page'),pdf)
                self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
                for t in (row['meaning_ar'],row['usage_note_ar'],*row['grammar'],*row['examples_ar']):
                    self.assertEqual(t,N(t))
                    self.assertNotRegex(t,'[А-Яа-яЁё]')
                if pos==43:
                    self.assertEqual(ref['verified_numeric_witness'],N('١٠٠ كِيلٍ'))
                    self.assertIn('https://quran.com/ar/al-anfal/66',row['sources'])
                if pos in (46,47):
                    self.assertTrue(ref['printed_lesson_label'].endswith('ة'))
                if pos==49:
                    self.assertIn(N('لَدَيْنَا'),ref['verified_lesson_phrase'])
