import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data'
SPECS = (
    ('entries','l1u7_029','فِي',104,262,267,'أُصَلِّي الْفَجْرَ فِي الْمَسْجِدِ.',None),
    ('entries_bayna_scan_verified_20261112','bayna_scan_v1_505','أَفْرَادُ',107,24,28,'كَمْ أَفْرَادُ الْأُسْرَةِ؟',None),
    ('entries_level3_07_08','l3u08_021','الْحِوَارُ',107,125,129,'مَتَى هَذَا الْحِوَارُ؟',None),
)

class Topic4ContextWords(unittest.TestCase):
    def test_exact_dialogue_and_picture_prompts(self):
        files = {f:{x['id']:x for x in json.loads((ROOT / (f+'.json')).read_text())['entries']}
                 for f in {i[0] for i in SPECS}}
        for n,(f,wid,form,pdf,p,d,ex,legacy) in enumerate(SPECS,106):
            with self.subTest(id=wid):
                e = files[f][wid]
                refs = [r for r in e['book_references'] if (r['book'],r['chapter']) == (1,4)]
                new, = (r for r in refs if r['source_type'] == 'print_textbook_lesson_word')
                self.assertEqual((new['part'],new['index'],new['printed_lesson_page'],new['pdf_lesson_page']),
                                 (1,n,pdf-22,pdf))
                self.assertEqual(new['printed_headword'],normalize('NFC',form))
                self.assertNotIn('printed_glossary_position',new)
                if legacy is not None:
                    self.assertTrue(any(r['source_type'] == 'independent_secondary_unit_glossary'
                                        and r['index'] == legacy for r in refs))
                self.assertEqual((e['source_provenance']['printed_page'], e['source_provenance']['pdf_page']),(p,d))
                self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
                self.assertEqual(e['example_evidence'][e['examples_ar'].index(normalize('NFC',ex))],
                                 'printed_textbook_example')
                for t in (e['meaning_ar'],e['usage_note_ar'],*e['grammar'],*e['examples_ar'],
                          *e['additional_meanings_ar'],*e['synonyms'],*e['antonyms']):
                    self.assertEqual(t,normalize('NFC',t))
                    self.assertNotRegex(t,'[А-Яа-яЁё]')
