import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Unit 1 official glossary links retain IDs and index order', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 1);
    final indexed = unit
        .expand((word) => word.bookReferences)
        .where((ref) =>
            ref['book'] == 1 &&
            ref['part'] == 1 &&
            ref['chapter'] == 1 &&
            ref['source_type'] == 'print_textbook_index_position');
    expect(indexed.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List<int>.generate(48, (i) => i + 1)));
    for (final (id, position, index, lessonPage) in const [
      ('bayna_print40_20261207_010', 1, 63, 31),
      ('demo15', 2, 14, 29),
      ('demo16', 3, 15, 29),
      ('bayna_scan_v1_179', 4, 64, 31),
      ('level1_topic1_003', 5, 3, 24),
      ('bayna_textbook_v1u1_006', 6, 65, 24),
      ('bayna_print32_20261206_003', 7, 66, 27),
      ('level1_topic1_052', 8, 52, 25),
      ('bayna_print32_20261206_013', 9, 67, 25),
      ('bayna_textbook_v1u1_010', 10, 68, 26),
      ('ch1_62', 11, 62, 26),
      ('bayna_textbook_v1u1_012', 12, 69, 24),
      ('bayna_textbook_v1u1_013', 13, 70, 31),
      ('level1_topic1_007', 14, 7, 27),
      ('bayna_textbook_v1u1_015', 15, 71, 24),
      ('bayna_textbook_v1u1_016', 16, 72, 31),
      ('bayna_textbook_v1u1_017', 17, 73, 24),
      ('demo11', 18, 17, 29),
      ('level1_topic1_018', 19, 18, 29),
      ('bayna_textbook_v1u1_020', 20, 74, 29),
      ('bayna_textbook_v1u1_021', 21, 75, 29),
      ('bayna_textbook_v1u1_022', 22, 76, 25),
      ('bayna_textbook_v1u1_023', 23, 77, 25),
      ('level1_topic1_054', 24, 54, 25),
      ('bayna_textbook_v1u1_025', 25, 78, 25),
      ('bayna_textbook_v1u1_026', 26, 79, 24),
      ('l1u4_030', 27, 80, 25),
      ('level1_topic1_053', 28, 53, 25),
      ('bayna_textbook_v1u1_029', 29, 81, 25),
      ('bayna_textbook_v1u1_030', 30, 82, 27),
      ('bayna_textbook_v1u1_031', 31, 83, 27),
      ('demo6', 32, 12, 29),
      ('bayna_textbook_v1u1_033', 33, 84, 28),
      ('l1u4_032', 34, 85, 26),
      ('bayna_textbook_v1u1_035', 35, 86, 26),
      ('level1_topic1_016', 36, 16, 29),
      ('bayna_textbook_v1u1_037', 37, 87, 26),
      ('level1_topic1_048', 38, 48, 29),
      ('level1_topic1_049', 39, 49, 29),
      ('l1u4_028', 40, 88, 26),
      ('level1_topic1_050', 41, 50, 29),
      ('level1_topic1_051', 42, 51, 29),
      ('bayna_textbook_v1u1_043', 43, 89, 29),
      ('bayna_textbook_v1u1_044', 44, 90, 31),
      ('bayna_textbook_v1u1_045', 45, 91, 24),
      ('bayna_textbook_v1u1_046', 46, 92, 24),
      ('bayna_textbook_v1u1_047', 47, 93, 27),
      ('bayna_textbook_v1u1_048', 48, 94, null),
    ]) {
      final word = unit.singleWhere((w) => w.id == id);
      final ref = word.bookReferences.singleWhere((ref) =>
          ref['book'] == 1 &&
          ref['chapter'] == 1 &&
          ref['source_type'] == 'print_textbook_index_position');
      expect(ref['index'], index);
      expect(ref['printed_glossary_position'], position);
      expect(ref['printed_glossary_page'], 235);
      expect(ref['pdf_glossary_page'], 257);
      expect(ref['pdf_lesson_page'], lessonPage);
      if (position == 48) {
        expect(ref['context_status'], 'printed_grammar_label_only');
        expect(ref.containsKey('printed_lesson_page'), isFalse);
      } else {
        expect(ref['context_status'], isNull);
      }
      if (position == 14) expect(word.isInChapter(3, 3), isTrue);
      if (position == 18) expect(word.isInChapter(3, 15), isTrue);
      if (position == 27) expect(word.isInChapter(1, 4), isTrue);
      if (position == 34) expect(word.isInChapter(1, 4), isTrue);
      if (position == 40) expect(word.isInChapter(1, 4), isTrue);
    }
  });
}
