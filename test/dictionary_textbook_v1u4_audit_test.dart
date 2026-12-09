import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Daily life index preserves distinct cards and scanned order', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 4);
    bool isIndex(Map<String, dynamic> ref) =>
        ref['book'] == 1 &&
        ref['part'] == 1 &&
        ref['chapter'] == 4 &&
        ref['source_type'] == 'print_textbook_index_position';
    final indexed = unit.expand((word) => word.bookReferences).where(isIndex);
    expect(
      indexed.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(36, (i) => i + 1)),
    );
    for (final (id, position, index, page) in const [
      ('l1u4_012', 1, 12, 104),
      ('bayna_scan_v1_394', 2, 37, 106),
      ('bayna_print35_20261206_013', 3, 38, 108),
      ('bayna_print37_20261206_008', 4, 39, 111),
      ('l1u8_028', 5, 40, 108),
      ('bayna_print63_20261207_001', 6, 41, 104),
      ('l1u11_027', 7, 42, 104),
      ('l2u09_016', 8, 43, 109),
      ('bayna_textbook_v1u4_009', 9, 44, 111),
      ('bayna_textbook_v1u4_010', 10, 45, 111),
      ('l1u4_004', 11, 4, 104),
      ('demo26', 12, 14, 104),
      ('bayna_textbook_v1u4_013', 13, 46, 111),
      ('bayna_textbook_v1u4_014', 14, 47, 106),
      ('bayna_textbook_v1u4_015', 15, 48, 104),
      ('l1u8_004', 16, 49, 104),
      ('l1u4_003', 17, 3, 104),
      ('l1u3_033', 18, 50, 108),
      ('l1u4_034', 19, 34, 109),
      ('l1u4_009', 20, 9, 109),
      ('l1u4_001', 21, 1, 104),
      ('l1u4_017', 22, 17, 106),
      ('l1u4_013', 23, 13, 104),
      ('demo0', 24, 11, 108),
      ('demo2', 25, 10, 109),
      ('l1u4_016', 26, 16, 106),
      ('l1u4_018', 27, 18, 106),
      ('l1u5_037', 28, 51, 104),
      ('l1u4_035', 29, 35, 108),
      ('l1u4_036', 30, 36, 108),
      ('l1u4_024', 31, 24, 104),
      ('l1u4_002', 32, 2, 104),
      ('bayna_textbook_v1u4_033', 33, 52, 106),
      ('l1u3_040', 34, 53, 104),
      ('bayna_textbook_v1u4_035', 35, 54, 106),
      ('bayna_textbook_v1u4_036', 36, 55, 106),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(isIndex);
      expect(ref['index'], index);
      expect(ref['printed_glossary_position'], position);
      expect(ref['printed_glossary_page'], 235);
      expect(ref['pdf_glossary_page'], 257);
      expect(ref['printed_lesson_page'], page - 22);
      expect(ref['pdf_lesson_page'], page);
      if (position == 16) {
        expect(ref['printed_headword'], 'السَّاعَةُ');
        expect(word.meaning, startsWith('وَحْدَةٌ'));
        expect(
          word.additionalMeanings,
          anyElement(startsWith('وَقْتٌ مُعَيَّنٌ')),
        );
        expect(
          word.bookReferences.any(
            (ref) =>
                ref['book'] == 1 && ref['chapter'] == 8 && ref['index'] == 4,
          ),
          isTrue,
        );
      }
      if (position == 28) {
        expect(ref['printed_headword'], 'لَا (نَافِيَةٌ)');
        expect(
          word.bookReferences.any(
            (ref) =>
                ref['book'] == 1 &&
                ref['chapter'] == 3 &&
                ref['printed_glossary_position'] == 41,
          ),
          isTrue,
        );
      }
      if (position == 29) {
        expect(ref['printed_headword'], 'مُبَكِّرًا');
        expect(word.antonyms, anyElement(startsWith('مُتَأَخِّرًا')));
      }
      if (position == 30) {
        expect(ref['printed_headword'], 'مُتَأَخِّرًا');
        expect(word.antonyms, anyElement(startsWith('مُبَكِّرًا')));
      }
      if (position == 10) {
        expect(word.arabic, 'ثَانٍ');
        expect(ref['printed_headword'], 'ثَانِي');
      }
    }
    expect(
      unit.singleWhere((w) => w.id == 'l1u4_008').bookReferences.any(isIndex),
      isFalse,
    );
    final tv = unit.singleWhere((w) => w.id == 'l2u09_016');
    expect(
      tv.bookReferences.any(
        (ref) => ref['book'] == 2 && ref['chapter'] == 9 && ref['index'] == 16,
      ),
      isTrue,
    );
  });
}
