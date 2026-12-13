import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(x):
    return normalize('NFC',x)

class BaynaPrint157RightTopTest(unittest.TestCase):
    def test_existing_nouns_preserve_ids_and_link_only_the_verified_source(self):
        a=get('entries_level3_13_14.json','l3u13_008')
        self.assertEqual(a['source_provenance']['cross_reference'],'رَعَى')
        self.assertFalse(a['book_references'][0]['official_end_glossary_checked'])
        b=get('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_025')
        self.assertEqual(b['source_provenance']['printed_plural'],'رُعُودٌ')
        self.assertEqual(b['source_provenance']['pdf_page'],161)
        self.assertEqual(b['examples_ar'][0],n('اِسْمَعِ الرَّعْدَ، سَيَنْزِلُ الْمَطَرُ إِنْ شَاءَ اللَّهُ.'))
        self.assertTrue(b['examples_ar'][1].endswith(n('مِنَ الصَّوَاعِقِ')))

    def test_new_heads_and_verse_subexcerpt_are_marked(self):
        filename='entries_bayna_print157_right_top_20261214.json'
        a=get(filename,'bayna_print157_20261214_001')
        b=get(filename,'bayna_print157_20261214_002')
        self.assertEqual(a['arabic'],'رُعَافٌ')
        self.assertEqual(a['examples_ar'][0],n('نَزَلَ رُعَافٌ كَثِيرٌ مِنْ أَنْفِهِ.'))
        self.assertEqual(b['arabic'],'رُعْبٌ')
        self.assertEqual(b['source_provenance']['quoted_scope'],'lexical_clause_with_headword_from_longer_printed_excerpt')
        self.assertTrue(b['examples_ar'][1].endswith(n('الرُّعْبَ')))
