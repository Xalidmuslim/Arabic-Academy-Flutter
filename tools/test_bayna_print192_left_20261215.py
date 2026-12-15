import json
import unicodedata
import unittest
from pathlib import Path


class Print192LeftTest(unittest.TestCase):
    def test_staffing_separate_from_vacancy_and_root_forms(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print192_left_top_20261215.json'
        files = json.loads((data / 'corpus_manifest.json').read_text())['files']
        self.assertTrue(f'assets/data/{f}' in files)
        vacancy, fond, masdar, keen, lips, lip = json.loads((data / f).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (vacancy, fond, masdar, keen, lips, lip)],
                         list(map(n, ['شَغَرَ', 'شَغِفَ', 'شَغْلٌ', 'شَغُوفٌ', 'شِفَاهٌ', 'شَفَةٌ'])))
        self.assertEqual(fond['example_evidence'][1], 'printed_quran_excerpt_related_verb')
        self.assertEqual(masdar['source_provenance']['cross_reference'], n('شَغَلَ'))
        self.assertEqual(lips['source_provenance']['cross_reference'], n('شَفَةٌ'))
        self.assertEqual(lip['examples_ar'][1], n('وَلِسَانًا وَشَفَتَيْنِ'))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)

        feel = row('entries_level3_15_16.json', 'l3u16_008')
        activate = row('entries_level2_15_16.json', 'l2u16_035')
        work = row('entries_bayna_textbook_v3u04_20261210.json', 'bayna_textbook_v3u04_028')
        occupy = row('entries_bayna_textbook_v3u13_20261210.json', 'bayna_textbook_v3u13_039')
        self.assertIn(n('غَابَ عَنْ شُعُورِهِ'), feel['examples_ar'][1])
        self.assertTrue(all(x == 'printed_source_example' for x in activate['example_evidence'][:4]))
        self.assertEqual(work['arabic'], n('شُغْلٌ'))
        self.assertEqual(occupy['source_provenance']['quran_reference'], '48:11')
        self.assertTrue(occupy['examples_ar'][1].endswith(n('شَغَلَتْنَا أَمْوَالُنَا وَأَهْلُونَا')))
