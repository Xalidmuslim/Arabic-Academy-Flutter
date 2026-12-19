import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Unit 2 official glossary links retain IDs and index order', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 2);
    const lessonIds = [
      'bayna_textbook_v1u1_021',
      'level1_topic1_016',
      'demo6',
      'demo_new0',
      'bayna_textbook_v1u1_lesson_102',
      'demo4',
      'bayna_textbook_v1u1_020',
      'demo1',
      'demo11',
      'l1u2_006',
      'level1_topic1_048',
      'level1_topic1_049',
      'demo15',
      'demo16',
      'level1_topic1_052',
      'bayna_print32_20261206_013',
      'level1_topic1_050',
      'level1_topic1_051',
    ];
    expect(
      unit.where((w) => w.bookReferences.any((ref) =>
          ref['book'] == 1 && ref['chapter'] == 2 &&
          ref['source_type'] == 'print_textbook_lesson_word')).map((w) => w.id),
      unorderedEquals(lessonIds),
    );
    final indexed = unit
        .expand((word) => word.bookReferences)
        .where((ref) =>
            ref['book'] == 1 &&
            ref['part'] == 1 &&
            ref['chapter'] == 2 &&
            ref['source_type'] == 'print_textbook_index_position');
    expect(indexed.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List<int>.generate(45, (i) => i + 1)));
    expect(
      filterWordsByChapter(words, 1, 4).any((w) => w.id == 'l1u4_033'),
      isTrue,
      reason: 'Existing Unit 4 reference must survive',
    );
    for (final (id, position, index, lessonPage) in const [
      ('demo13', 1, 10, 55),
      ('l1u2_016', 2, 16, 53),
      ('bayna_print39_20261207_009', 3, 37, 53),
      ('l1u2_025', 4, 25, 55),
      ('demo12', 5, 1, 51),
      ('bayna_textbook_v1u2_006', 6, 38, 54),
      ('l1u4_033', 7, 39, 54),
      ('demo14', 8, 11, 55),
      ('bayna_print37_20261206_012', 9, 40, 54),
      ('bayna_print38_20261206_014', 10, 41, 54),
      ('bayna_textbook_v1u2_011', 11, 42, 57),
      ('l1u2_034', 12, 34, 54),
      ('bayna_textbook_v1u2_013', 13, 43, 57),
      ('l1u2_008', 14, 8, 51),
      ('l1u2_009', 15, 9, 51),
      ('l1u2_026', 16, 26, 54),
      ('l2u11_009', 17, 44, 52),
      ('bayna_textbook_v1u2_018', 18, 45, 57),
      ('bayna_textbook_v1u2_019', 19, 46, 57),
      ('l1u2_023', 20, 23, 52),
      ('l1u2_036', 21, 36, 54),
      ('bayna_textbook_v1u2_022', 22, 47, 52),
      ('level1_topic1_023', 23, 2, 51),
      ('demo7', 24, 48, 51),
      ('bayna_textbook_v1u2_025', 25, 49, 57),
      ('l1u2_012', 26, 12, 53),
      ('l1u2_013', 27, 13, 53),
      ('l1u2_027', 28, 27, 54),
      ('l1u6_021', 29, 50, 54),
      ('l1u7_029', 30, 51, 54),
      ('demo31', 31, 35, 54),
      ('l2u11_007', 32, 52, 54),
      ('bayna_textbook_v1u2_033', 33, 53, 65),
      ('l1u2_031', 34, 31, 54),
      ('l1u2_028', 35, 28, 54),
      ('l1u2_029', 36, 29, 55),
      ('l1u2_007', 37, 7, 51),
      ('l1u4_027', 38, 54, 50),
      ('l1u2_030', 39, 30, 54),
      ('bayna_textbook_v1u2_040', 40, 55, 60),
      ('bayna_textbook_v1u2_041', 41, 56, 62),
      ('bayna_textbook_v1u2_042', 42, 57, 54),
      ('l1u2_003', 43, 3, 51),
      ('l1u2_004', 44, 4, 51),
      ('l1u4_031', 45, 58, 54),
    ]) {
      final word = unit.singleWhere((w) => w.id == id);
      final ref = word.bookReferences.singleWhere((ref) =>
          ref['book'] == 1 &&
          ref['chapter'] == 2 &&
          ref['source_type'] == 'print_textbook_index_position');
      expect(ref['index'], index);
      expect(ref['printed_glossary_position'], position);
      expect(ref['printed_glossary_page'], 235);
      expect(ref['pdf_glossary_page'], 257);
      expect(ref['pdf_lesson_page'], lessonPage);
      if (position == 38 || position == 45) {
        expect(ref['printed_headword'], position == 38 ? 'مَنْ؟' : 'يَا (النِّدَاءُ)');
        expect(word.bookReferences.any((ref) =>
            ref['book'] == 1 && ref['chapter'] == 4), isTrue);
      }
      if (position == 29) {
        expect(ref['printed_headword'], 'الْفَجْرُ');
        expect(word.bookReferences.any((ref) =>
            ref['book'] == 1 && ref['chapter'] == 6), isTrue);
      }
      if (position == 32) {
        expect(ref['printed_headword'], 'الْقُرْآنُ');
        expect(word.bookReferences.any((ref) =>
            ref['book'] == 2 && ref['chapter'] == 11), isTrue);
      }
      if (position == 17) {
        expect(ref['printed_headword'], 'الرَّسُولُ');
        expect(word.bookReferences.any((ref) =>
            ref['book'] == 2 && ref['chapter'] == 11 && ref['index'] == 9),
            isTrue);
      }
    }
  });
}
