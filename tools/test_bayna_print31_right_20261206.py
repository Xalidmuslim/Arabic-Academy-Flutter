"""Printed source roles, Unicode and historic IDs for the start of page 31."""
import json
import unicodedata as ud
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='assets/data/entries_bayna_print31_20261206.json'

class PrintThirtyOneNewWork(unittest.TestCase):
    def test_book_headwords_and_existing_roles(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        self.assertEqual(manifest.count(NAME),1)
        rows=[e for f in manifest for e in json.loads((ROOT/f).read_text())['entries']]
        for word,id,scope,nprint in [
            ('أَمْكِنَةٌ','bayna_print31_20261206_001','standalone_headword_and_cross_reference',0),
            ('أَمَلٌ','l3u16_021','standalone_headword_gloss_and_attributed_examples',2),
            ('إِمْلَاءٌ','editorial_daily_education_20261025_040','standalone_headword_and_cross_reference',0),
            ('أَمْلَسُ','ind_adjective_material_20261025_006','standalone_headword_gloss_and_attributed_examples',1),
            ('أَمْلَى','editorial_verbs_learning_20261025_046','standalone_headword_gloss_and_attributed_examples',2),
            ('أُمَمٌ','bayna_print31_20261206_002','standalone_headword_and_cross_reference',0),
            ('آمَنَ','l2u11_034','standalone_headword_gloss_and_attributed_examples',3),
            ('آمِنٌ','ind_adjective_context_20261025_040','standalone_headword_gloss_and_attributed_examples',1),
            ('أُمَنَاءُ','bayna_print31_20261206_003','standalone_headword_and_cross_reference',0),
            ('أُمْنِيَّةٌ','bayna_print31_20261206_004','standalone_headword_gloss_and_attributed_examples',2),
            ('أُمَّهَاتٌ','bayna_print31_20261206_005','standalone_headword_and_cross_reference',0),
            ('أَمْهَلَ','bayna_print31_20261206_006','standalone_headword_gloss_and_attributed_examples',2),
            ('أَمْوَاتٌ','bayna_print31_20261206_007','standalone_headword_and_cross_reference',0),
            ('أَمْوَاجٌ','bayna_print31_20261206_008','standalone_headword_and_cross_reference',0),
            ('أَمْوَالٌ','bayna_print31_20261206_009','standalone_headword_and_cross_reference',0),
            ('أُمُورٌ','bayna_print31_20261206_010','standalone_headword_and_cross_reference',0),
            ('أُمُومَةٌ','bayna_print31_20261206_011','standalone_headword_gloss_and_attributed_examples',1),
            ('أُمِّيٌّ','bayna_print31_20261206_012','standalone_headword_gloss_and_attributed_examples',2),
            ('أَمِيرٌ','bayna_print31_20261206_013','standalone_headword_gloss_and_attributed_examples',2),
            ('آمِينَ','bayna_print31_20261206_014','standalone_headword_gloss_and_attributed_examples',0),
            ('أَمِينٌ','ind_adjective_character_20261025_010','standalone_headword_gloss_and_attributed_examples',2),
            ('آنَ','bayna_print31_20261206_015','standalone_headword_gloss_and_attributed_examples',3),
            ('الْآنَ','bayna_print31_20261206_016','standalone_headword_gloss_and_attributed_examples',1),
            ('أَنَّ / إِنَّ','bayna_print31_20261206_017','standalone_headword_gloss_and_attributed_examples',2),
        ]:
            with self.subTest(word=word):
                matches=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in matches],[id])
                e=matches[0]
                self.assertEqual(e['source_provenance']['evidence_scope'],scope)
                self.assertEqual((e['source_provenance']['printed_page'], e['source_provenance']['pdf_page']),(31,35))
                self.assertEqual(len(e['example_evidence']),len(e['examples_ar']))
                self.assertEqual(e['example_evidence'].count('printed_source_example'),nprint)
                for s in [e['arabic'],e['meaning_ar'],e['usage_note_ar'],*e['grammar'],*e['examples_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')

    def test_safety_adjective_does_not_assert_unverified_hadith_wording(self):
        path=ROOT/'assets/data/entries_adjectives_context_20261025.json'
        row=next(e for e in json.loads(path.read_text())['entries'] if e['id']=='ind_adjective_context_20261025_040')
        self.assertEqual(row['visual_verification']['unresolved_printed_example'],
                         'hadith_wording_not_matched_to_verified_transmission')
        self.assertFalse(any('سِرْبِهِ' in example for example in row['examples_ar']))

    def test_keep_intransitive_evidence_gap_and_wave_cross_reference_separate(self):
        rows={r['id']:r for r in json.loads((ROOT/NAME).read_text())['entries']}
        self.assertEqual(rows['bayna_print31_20261206_006']['visual_verification']['unresolved_printed_sense'],
                         'intransitive_gloss_requires_independent_confirmation')
        self.assertEqual(rows['bayna_print31_20261206_008']['source_provenance']['cross_reference'], 'مَوْجَةٌ')
