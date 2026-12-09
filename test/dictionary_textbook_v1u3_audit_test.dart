import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Housing index records retain existing cards and exact scan order', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 3);
    final indexed = unit.expand((word) => word.bookReferences).where((ref) =>
        ref['book'] == 1 &&
        ref['part'] == 1 &&
        ref['chapter'] == 3 &&
        ref['source_type'] == 'print_textbook_index_position');
    expect(indexed.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(52, (i) => i + 1)));
    for (final (id, position, index, page) in const [
      ('l1u3_012', 1, 12, 82),
      ('l1u3_048', 2, 48, 85),
      ('l1u3_047', 3, 47, 85),
      ('l1u3_023', 4, 23, 82),
      ('l1u3_032', 5, 32, 82),
      ('l1u3_050', 6, 50, 85),
      ('l1u3_015', 7, 15, 83),
      ('bayna_textbook_v1u3_008', 8, 53, 82),
      ('l1u9_015', 9, 54, 82),
      ('demo3', 10, 55, 80),
      ('l1u5_035', 11, 56, 82),
      ('demo1', 12, 4, 78),
      ('l1u3_035', 13, 35, 80),
      ('l1u3_049', 14, 49, 85),
      ('l1u3_019', 15, 19, 83),
      ('demo5', 16, 3, 78),
      ('l1u3_052', 17, 52, 85),
      ('l1u3_008', 18, 8, 80),
      ('l1u3_001', 19, 1, 78),
      ('bayna_textbook_v1u3_020', 20, 57, 80),
      ('bayna_textbook_v1u1_016', 21, 58, 80),
      ('l1u3_051', 22, 51, 85),
      ('demo28', 23, 36, 81),
      ('l1u3_010', 24, 10, 81),
      ('level1_topic1_028', 25, 6, 78),
      ('l1u3_046', 26, 46, 85),
      ('l1u3_014', 27, 14, 83),
      ('l1u3_016', 28, 16, 83),
      ('l1u3_020', 29, 20, 83),
      ('l1u3_013', 30, 13, 83),
      ('l1u3_029', 31, 29, 79),
      ('l1u3_005', 32, 5, 78),
      ('bayna_textbook_v1u3_033', 33, 59, 82),
      ('l1u3_022', 34, 22, 82),
      ('l1u2_027', 35, 60, 80),
      ('bayna_textbook_v1u3_036', 36, 61, 83),
      ('bayna_textbook_v1u3_037', 37, 62, 83),
      ('l1u3_018', 38, 18, 83),
      ('bayna_textbook_v1u3_039', 39, 63, 80),
      ('l1u3_043', 40, 43, 80),
      ('l1u5_037', 41, 64, 78),
      ('l1u3_045', 42, 45, 80),
      ('ind_noun_commerce_20261026_144', 43, 65, 80),
      ('l1u4_030', 44, 66, null),
      ('l1u4_029', 45, 67, 82),
      ('l1u3_021', 46, 21, 83),
      ('ind_noun_commerce_20261026_143', 47, 68, 80),
      ('bayna_textbook_v1u3_048', 48, 69, 80),
      ('l1u9_016', 49, 70, 82),
      ('l1u3_002', 50, 2, 79),
      ('demo_new2', 51, 17, 83),
      ('bayna_textbook_v1u3_052', 52, 71, 80),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere((r) =>
          r['source_type'] == 'print_textbook_index_position' &&
          r['book'] == 1 &&
          r['part'] == 1 &&
          r['chapter'] == 3);
      expect(ref['index'], index);
      expect(ref['printed_glossary_position'], position);
      expect(ref['printed_glossary_page'], 235);
      expect(ref['pdf_glossary_page'], 257);
      expect(ref['printed_lesson_page'], page == null ? null : page - 22);
      if (position == 44) {
        expect(ref.containsKey('pdf_lesson_page'), isFalse);
        expect(ref.containsKey('printed_lesson_page'), isFalse);
        expect(ref['context_status'], 'printed_grammar_label_only');
        expect(word.bookReferences.any((r) =>
            r['book'] == 1 && r['chapter'] == 1 &&
            r['printed_glossary_position'] == 27), isTrue);
      }
      if (position == 41) {
        expect(word.additionalMeanings, anyElement(contains('جَوَاب')));
        expect(word.antonyms, anyElement(startsWith('نَعَمْ')));
      }
      expect(ref['pdf_lesson_page'], page);
      if (position == 35) {
        expect(ref['printed_headword'], 'غُرَفٌ');
        expect(word.bookReferences.any((r) =>
            r['book'] == 1 && r['chapter'] == 2 &&
            r['printed_glossary_position'] == 28), isTrue);
      }
      if (position == 40) {
        expect(ref['printed_headword'], 'كَمْ؟');
      }
      if (position == 25) {
        expect(word.meaning, startsWith('رَمْزٌ'));
        expect(word.additionalMeanings, anyElement(contains('الشَّقَّةِ')));
        expect(word.bookReferences.any((r) =>
            r['book'] == 1 && r['chapter'] == 1 && r['index'] == 28), isTrue);
      }
      if (position == 21) {
        expect(ref['printed_headword'], 'خَمْسٌ');
        expect(word.bookReferences.any((r) =>
            r['book'] == 1 && r['chapter'] == 1 &&
            r['printed_glossary_position'] == 16), isTrue);
      }
      if (position == 13) {
        expect(ref['printed_headword'], 'تَفَضَّلْ (اُدْخُلْ)');
      }
    }
  });
}
