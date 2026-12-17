import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print345RightMiddle(unittest.TestCase):
    def test_exact_print_plural_links_and_hamza(self):
        r=rows('entries_bayna_print345_right_middle_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مَوَالٍ','مَوَالِيدُ','مَوَانِعُ','مَوَانِئُ','مَوَاهِبُ','مَوْبِقٌ'])
        self.assertEqual([x['source_provenance']['cross_reference'] for x in r[:5]],['مَوْلًى','مَوْلُودٌ','مَانِعٌ','مِينَاءٌ','مَوْهِبَةٌ'])
        self.assertEqual(r[0]['source_provenance']['printed_definite_variant'],'الْمَوَالِي')

    def test_barrier_verse_boundaries_and_print_scope(self):
        r=rows('entries_bayna_print345_right_middle_20261217.json')[-1]
        self.assertEqual(r['examples_ar'],['وَجَعَلْنَا بَيْنَهُمْ مَوْبِقًا'])
        self.assertEqual(r['example_evidence'],['printed_quran_excerpt'])
        self.assertEqual(r['source_provenance']['quran_reference'],'18:52')
        self.assertIn('مَوَابِقُ',r['grammar'][0])
        self.assertIn('مُوبَقٍ',r['usage_note_ar'])
