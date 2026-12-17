import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path(__file__).resolve().parents[1]/'assets/data'
def n(x): return normalize('NFC',x)
def rows(f): return json.loads((D/f).read_text())['entries']
def entry(f,k): return next(e for e in rows(f) if e['id']==k)

class Print371RightHead(unittest.TestCase):
    def test_derivations_and_split_from_letter(self):
        insult,whisper,margin,tear=rows('entries_bayna_print371_right_head_20261217.json')
        self.assertEqual(insult['arabic'],'هُمَزَةٌ')
        self.assertEqual(insult['source_provenance']['quran_reference'],'104:1')
        self.assertEqual(insult['example_evidence'][1],'printed_quran_full_verse')
        self.assertEqual(whisper['source_provenance']['cross_reference'],'هَمَسَ')
        self.assertEqual(margin['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
        self.assertIn('يَهْمَعُ',tear['grammar'][0])
        self.assertIn('يَهْمُعُ',tear['grammar'][0])

    def test_old_whisper_id_roundtrips_with_exact_excerpt(self):
        x=entry('entries_verbs_home_20261025.json','editorial_verbs_home_20261025_023')
        self.assertEqual(x['examples_ar'][1],n('وَخَشَعَتِ الْأَصْوَاتُ لِلرَّحْمَٰنِ فَلَا تَسْمَعُ إِلَّا هَمْسًا'))
        self.assertEqual(x['source_provenance']['quran_reference'],'20:108')
        self.assertEqual(x['example_evidence'][1],'printed_quran_excerpt')

    def test_provenance_matches_manifest_page_and_segment(self):
        for fn,pp,pdf,c,seg in [
            ('entries_bayna_print370_left_head_20261217.json',370,373,'left','left_head'),
            ('entries_bayna_print370_left_tail_20261217.json',370,373,'left','left_tail'),
            ('entries_bayna_print371_right_head_20261217.json',371,374,'right','right_head'),
        ]:
            for e in rows(fn):
                for key in ('source_provenance','visual_verification'):
                    p=e[key]
                    self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column'],p['print_segment']),
                                     (pp,pdf,c,seg),e['id'])

    def test_partial_weak_witness_does_not_close_whole_quote(self):
        x=entry('entries_bayna_print370_left_head_20261217.json','bayna_print370_left_head_20261217_1845')
        self.assertEqual(x['visual_verification']['status'],'printed_hadith_wording_requires_separate_review')
        self.assertEqual(x['source_provenance']['attested_hadith_clause'],n('كَفَاهُ اللَّهُ سَائِرَ هُمُومِهِ'))
        self.assertTrue(x['source_provenance']['full_printed_hadith_attribution_open'])
        self.assertNotIn(n('كَفَاهُ اللَّهُ سَائِرَ هُمُومِهِ'),' '.join(x['examples_ar']))
