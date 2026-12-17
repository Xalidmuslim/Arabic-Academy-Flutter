import json
from pathlib import Path
import unittest
from unicodedata import normalize

DATA=Path(__file__).resolve().parents[1]/'assets/data'


def card(file,key):
    return next(x for x in json.loads((DATA/file).read_text())['entries'] if x['id']==key)


def n(s):
    return normalize('NFC',s)


class Print364LeftVariant(unittest.TestCase):
    def test_exact_printed_raw_variant_does_not_replace_existing_headword(self):
        x=card('entries_adjectives_material_20261025.json','ind_adjective_material_20261025_082')
        self.assertEqual(x['arabic'],n('نِيءٌ'))
        self.assertEqual(x['source_provenance']['printed_headword'],n('نَيِّئٌ'))
        self.assertEqual(x['source_provenance']['editorial_lemma_variant'],n('نِيءٌ'))
        self.assertEqual(x['examples_ar'][0],n('بَعْضُ النَّاسِ يَأْكُلُونَ اللَّحْمَ نَيِّئًا.'))
        self.assertIn(n('نَاضِجٌ'),x['antonyms'])

    def test_intention_preserves_attribution_and_hadith_boundary(self):
        x=card('entries_level2_11_12.json','l2u11_028')
        self.assertFalse(x['book_reference']['official_end_glossary_checked'])
        self.assertEqual(x['example_evidence'][0],'printed_hadith_excerpt')
        self.assertEqual(x['examples_ar'][0],n('إِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ، وَإِنَّمَا لِكُلِّ امْرِئٍ مَا نَوَى'))
        self.assertIn(n('نَوَايَا'),x['grammar'][0])
