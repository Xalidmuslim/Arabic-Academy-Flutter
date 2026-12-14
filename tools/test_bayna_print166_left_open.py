import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(text):
    return normalize('NFC',text)
def get(name,id):
    return next(x for x in json.loads((D/name).read_text())['entries'] if x['id']==id)

class BaynaPrint166LeftOpenTest(unittest.TestCase):
    def test_breath_alley_and_bird_chirp_have_exact_witnesses(self):
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        name='entries_bayna_print166_left_open_20261214.json'
        self.assertIn('assets/data/'+name,manifest['files'])
        noun=get('entries_nouns_health_20261025.json','ind_noun_health_20261025_054')
        copy=get('entries_editorial_health_anatomy_20261027.json','editorial_health_anatomy_20261027_041')
        b,c=json.loads((D/name).read_text())['entries']
        self.assertEqual([b['arabic'],c['arabic']], list(map(n,['زُقَاقٌ','زَقْزَقَ'])))
        for row in [noun,copy,b,c]:
            p=row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(166,170,'left'))
        for row in [noun,copy]:
            self.assertEqual(row['source_provenance']['quran_reference'],'11:106; 25:12')
            self.assertEqual(row['example_evidence'][:3],['printed_source_example','printed_quran_excerpt','printed_quran_excerpt'])
            self.assertIn(n('غَازُ الْأُكْسِجِينِ'),row['examples_ar'][0])
            self.assertIn(n('خَلِيطُ غَازَاتٍ'),row['usage_note_ar'])
            self.assertEqual(row['examples_ar'][1],n('فَأَمَّا الَّذِينَ شَقُوا فَفِي النَّارِ لَهُمْ فِيهَا زَفِيرٌ وَشَهِيقٌ'))
            self.assertEqual(row['examples_ar'][2],n('إِذَا رَأَتْهُمْ مِنْ مَكَانٍ بَعِيدٍ سَمِعُوا لَهَا تَغَيُّظًا وَزَفِيرًا'))
        self.assertEqual(noun['examples_ar'][3],n('أَخْرَجَ الْمَرِيضُ زَفِيرًا بَطِيئًا.'))
        self.assertEqual(copy['examples_ar'][3],n('أَطْلَقَ الرَّجُلُ زَفِيرًا بَعْدَ الشَّهِيقِ.'))
        self.assertIn(n('يُذَكَّرُ وَيُؤَنَّثُ'),b['grammar'][0])
        self.assertEqual(c['source_provenance']['printed_present'],'يُزَقْزِقُ')
