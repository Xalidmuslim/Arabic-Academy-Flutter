import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data'
SPECS = (
    ('entries','l1u4_027','مَنْ',105,338,341,'مَنْ يَسْتَيْقِظُ عِنْدَ الْفَجْرِ؟',27),
    ('entries','l1u4_025','كَيْفَ',105,288,293,'كَيْفَ يَذْهَبُ؟',25),
    ('entries','l1u4_006','الْعَمَلِ',106,237,242,'هَذَا يَوْمُ الْعَمَلِ.',6),
    ('entries','l1u4_031','يَا',106,384,386,'مَاذَا سَتَفْعَلُ يَا طَارِقُ؟',31),
    ('entries','l1u2_017','الْبِنْتُ',119,72,76,'مَاذَا تَفْعَلُ الْبِنْتُ؟',None),
    ('entries_bayna_textbook_v1u14_20261209','bayna_textbook_v1u14_022','الرَّجُلُ',119,153,157,'مَاذَا يَفْعَلُ الرَّجُلُ؟',None),
)

class Topic4Speaking(unittest.TestCase):
    def test_exact_dialogue_and_picture_prompts(self):
        files = {f:{x['id']:x for x in json.loads((ROOT / (f+'.json')).read_text())['entries']}
                 for f in {i[0] for i in SPECS}}
        for n,(f,wid,form,pdf,p,d,ex,legacy) in enumerate(SPECS,94):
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
