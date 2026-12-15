"""Printed p. 229: skip the carryover from p. 228 and retain exact excerpt boundaries."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize("NFC",x)
def data(f):
    return json.loads((D/f).read_text())
class Print229TopTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print229_right_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(229,234,'right'))
        tool,=obj['entries']
        self.assertEqual(tool['arabic'],n('عُدَّةٌ'))
        a=next(x for x in data('entries.json')['entries'] if x['id']=='level1_topic1_022')
        b=next(x for x in data('entries_editorial_agriculture_20261026.json')['entries'] if x['id']=='editorial_agriculture_20261026_111')
        self.assertEqual(a['source_provenance']['quran_reference'],'10:5')
        self.assertEqual(b['source_provenance']['quran_reference'],'2:61')
        self.assertEqual(a['examples_ar'][1],n('وَقَدَّرَهُ مَنَازِلَ لِتَعْلَمُوا عَدَدَ السِّنِينَ وَالْحِسَابَ مَا خَلَقَ اللَّهُ ذَلِكَ إِلَّا بِالْحَقِّ'))
        self.assertEqual(b['examples_ar'][0],n('مِمَّا تُنْبِتُ الْأَرْضُ مِنْ بَقْلِهَا وَقِثَّائِهَا وَفُومِهَا وَعَدَسِهَا وَبَصَلِهَا'))
