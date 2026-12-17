import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(): return json.loads((D/'entries_bayna_print369_right_tail_20261217.json').read_text())['entries']

class Print369RightTail(unittest.TestCase):
    def test_quake_mock_and_jesting_and_defeat_have_exact_spans(self):
        rr=rows()
        for i,ref,span,example in [
            (0,'19:25','printed_quran_full_verse','وَهُزِّي إِلَيْكِ بِجِذْعِ النَّخْلَةِ تُسَاقِطْ عَلَيْكِ رُطَبًا جَنِيًّا'),
            (1,'2:15','printed_quran_full_verse','اللَّهُ يَسْتَهْزِئُ بِهِمْ وَيَمُدُّهُمْ فِي طُغْيَانِهِمْ يَعْمَهُونَ'),
            (4,'86:14','printed_quran_full_verse','وَمَا هُوَ بِالْهَزْلِ'),
            (5,'2:251','printed_quran_excerpt','فَهَزَمُوهُمْ بِإِذْنِ اللَّهِ')]:
            e=rr[i]
            self.assertEqual(e['source_provenance']['quran_reference'],ref)
            self.assertEqual(e['example_evidence'][1],span)
            self.assertEqual(e['examples_ar'][1],normalize('NFC',example))

    def test_mockery_masdar_conflict_and_plural_are_preserved(self):
        _,verb,plural,lion,joke,_=rows()
        self.assertEqual(verb['source_provenance']['printed_masdar_conflict'],'هَزْءًا')
        self.assertIn('هُزُؤٌ',verb['grammar'][0])
        self.assertEqual(plural['source_provenance']['cross_reference'],'هَزِيمَةٌ')
        self.assertIn('هَزَابِرُ',lion['grammar'][0])
        self.assertIn(normalize('NFC','الْجِدُّ'),joke['antonyms'][0])
