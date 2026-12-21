import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data'
SPECS = (
    ('entries_bayna_print38_20261206','bayna_print38_20261206_014','أَيْنَ',104,38,42,'أَيْنَ تُصَلِّي الْفَجْرَ؟',None),
    ('entries','l1u3_024','يَوْمُ',106,385,387,'هَذَا يَوْمُ الْعُطْلَةِ.',None),
    ('entries_bayna_textbook_v1u1_20261208','bayna_textbook_v1u1_043','وَ',106,373,376,'وَأَنَا سَأَقْرَأُ الْقُرْآنَ.',None),
)

class Topic4ScopeReview(unittest.TestCase):
    def test_exact_dialogue_examples_keep_provenance(self):
        files = {f:{x['id']:x for x in json.loads((ROOT / (f+'.json')).read_text())['entries']}
                 for f in {i[0] for i in SPECS}}
        for n,(f,wid,form,pdf,p,d,ex,legacy) in enumerate(SPECS,109):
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
