import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint175RightBottomTest(unittest.TestCase):
    def test_p175_right_bottom(self):
        name = 'entries_bayna_print175_right_bottom_20261214.json'
        self.assertIn(name, (D / 'corpus_manifest.json').read_text())
        rows = json.loads((D / name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows], ['سِحْرٌ', 'سَحَرَةٌ', 'سَحَلَ', 'سَحَنَ', 'سَحِيقٌ'])
        self.assertEqual(rows[1]['source_provenance']['cross_reference'], 'سَاحِرٌ')
        for row, i, q, excerpt in [(rows[0], 0, '2:102', 'يُعَلِّمُونَ النَّاسَ السِّحْرَ'),
                        (rows[4], 1, '22:31', 'أَوْ تَهْوِي بِهِ الرِّيحُ فِي مَكَانٍ سَحِيقٍ')]:
            self.assertEqual(row['source_provenance']['quran_reference'], q)
            self.assertEqual(row['examples_ar'][i], normalize('NFC', excerpt))
            self.assertEqual(row['example_evidence'][i], 'printed_quran_excerpt')
