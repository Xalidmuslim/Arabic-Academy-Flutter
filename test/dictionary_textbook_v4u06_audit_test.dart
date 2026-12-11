import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 6 links all thirty-eight original positions', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 6);
    final expected = <String>[
      'ind_noun_education_20261025_098',
      'bayna_print47_20261207_001',
      'bayna_print54_20261207_014',
      'bayna_print32_20261206_007',
      'bayna_textbook_v4u06_005',
      'bayna_textbook_v4u06_006',
      'bayna_textbook_v4u06_007',
      'bayna_textbook_v4u06_008',
      'level1_topic1_020',
      'bayna_textbook_v4u06_010',
      'bayna_textbook_v4u06_011',
      'bayna_textbook_v4u06_012',
      'editorial_culinary_20261026_030',
      'l2u06_023',
      'bayna_textbook_v4u06_015',
      'l1u3_039',
      'editorial_time_20261026_093',
      'l1u10_005',
      'bayna_textbook_v2u13_019',
      'l3u15_020',
      'bayna_textbook_v4u06_021',
      'bayna_textbook_v1u15_031',
      'l1u9_014',
      'demo23',
      'bayna_textbook_v4u06_025',
      'bayna_textbook_v4u06_026',
      'bayna_textbook_v4u06_027',
      'bayna_textbook_v4u06_028',
      'ind_adjective_character_20261025_092',
      'l2u12_006',
      'bayna_textbook_v4u06_031',
      'l4draft02_004',
      'bayna_textbook_v4u06_033',
      'bayna_textbook_v4u06_034',
      'l1u8_008',
      'bayna_textbook_v4u06_036',
      'bayna_textbook_v4u06_037',
      'bayna_textbook_v4u06_038',
    ];
    final exact = <String>[
      'الارْتِباطُ',
      'استقام / تَستقيمَ',
      'اكْتِسابِ',
      'أُناس',
      'بَريقٌ',
      'تأكّد / يَتَأكّدَ',
      'تَبِعَ / يَتْبَعُ',
      'تَحْصيلِ',
      'تَدْريبِ',
      'تَعَرّفَ / يَتَعَرّفَ',
      'تَعَطّلَ / يَتَعَطّلُ',
      'حَرَثَ / يَحْرُثُ',
      'خبّاز',
      'خِبْرَة',
      'خَبَزَ / يَخْبِزُ',
      'خَدَمَ / يَخدِمَ',
      'خُطّة',
      'دَرَجاتٍ',
      'رَبٌّ',
      'رِزْقٌ',
      'سُخْرِيّاً',
      'سَليم',
      'سَمَحَ / يَسْمَحُ',
      'صَعْبٌ',
      'صَواب',
      'غَلَبَ / يَغْلِبُ',
      'مُتَفاوِتٌ',
      'مُرْتَبِط',
      'مَرِنٌ',
      'مُسْتَقْبَلَ',
      'مُسَخّرٌ',
      'مَصالِح',
      'مُعاشَرَة',
      'مَعِيشَة',
      'مِهَن',
      'ميزات',
      'مُيَسّرٌ',
      'مُيول',
    ];
    for (var i = 0; i < expected.length; i++) {
      final card = unit.singleWhere((w) => w.id == expected[i]);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['source_type'] == 'print_textbook_index_position' &&
            r['book'] == 4 &&
            r['part'] == 1 &&
            r['chapter'] == 6,
      );
      expect(ref['printed_headword'], exact[i]);
      expect(ref['printed_glossary_position'], i + 1);
      expect(ref['index'], 34 + i);
      expect(ref['printed_glossary_page'], 201);
      expect(ref['pdf_glossary_page'], 219);
      expect(ref['printed_lesson_page'], 125);
      expect(ref['pdf_lesson_page'], 143);
    }
    final refs = unit
        .expand((w) => w.bookReferences)
        .where(
          (r) =>
              r['source_type'] == 'print_textbook_index_position' &&
              r['book'] == 4 &&
              r['part'] == 1 &&
              r['chapter'] == 6,
        );
    expect(
      refs.map((r) => r['printed_glossary_position']),
      unorderedEquals(List.generate(38, (i) => i + 1)),
    );
    expect(unit.length, 71);
  });
}
