import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
U='entries_bayna_textbook_v1u5_20261209.json'
E='entries.json'
O='entries_bayna_textbook_v1u1_20261208.json'
CASES=(
 (E,'l1u5_024',50,138,356,'نَحِيفٌ'),
 (O,'bayna_textbook_v1u1_044',51,132,376,'وَاحِدٌ'),
 (E,'l1u5_002',52,132,378,'وَجْبَةٌ'),
 (E,'l1u5_002',53,132,378,'وَجْبَةٌ'),
 (E,'l1u15_021',54,132,None,'وَزْنٌ'),
 (E,'l1u3_024',55,132,387,'يَوْمٌ'),
)
N=lambda s:normalize('NFC',s)

class Topic5Positions50To55(unittest.TestCase):
    def test_textbook_evidence_and_existing_ids(self):
        corpora={f:json.loads((ROOT/f).read_text())['entries'] for f in (E,U,O)}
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
                if pos==50:
                    self.assertEqual(ref['verified_antonym'],N('سَمِينٌ'))
                if pos in (52,53):
                    spelling='وَجَبَات' if pos==52 else 'وَجْبَة'
                    self.assertEqual(ref['verified_index_spelling'],N(spelling))
                    self.assertEqual(ref['printed_headword'],N(spelling+'ٌ'))
                if pos==54:
                    self.assertEqual(row['related_print_source']['pdf_page'],380)
                    self.assertNotIn('source_provenance',row)

    def test_all_topic5_index_positions_verified_without_duplicate_cards(self):
        positions={}
        supplemental=set()
        for f in ROOT.glob('entries*.json'):
            for row in json.loads(f.read_text())['entries']:
                for ref in row.get('book_references',[]):
                    if (ref['book'],ref['chapter'])!=(1,5):
                        continue
                    if ref.get('part')==1 and ref.get('printed_glossary_position'):
                        pos=ref['printed_glossary_position']
                        self.assertNotIn(pos,positions)
                        self.assertTrue(ref.get('verified_textbook_pdf_page') or ref.get('additional_example_pdf_page') or ref.get('pdf_lesson_page'))
                        positions[pos]=row['id']
                    elif ref.get('source_type')=='independent_secondary_unit_glossary':
                        supplemental.add(row['id'])
        self.assertEqual(set(positions),set(range(1,56)))
        self.assertEqual(len(set(positions.values())),54)
        self.assertEqual(positions[52],positions[53])
        self.assertEqual(len(supplemental-set(positions.values())),8)
