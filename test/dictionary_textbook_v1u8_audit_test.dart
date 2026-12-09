import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Work index keeps one clock card for three book positions', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 8);
    bool isIndex(Map<String, dynamic> ref) =>
        ref['book'] == 1 &&
        ref['part'] == 1 &&
        ref['chapter'] == 8 &&
        ref['source_type'] == 'print_textbook_index_position';
    final indexed = unit.expand((word) => word.bookReferences).where(isIndex);
    expect(
      indexed.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(18, (i) => i + 1)),
    );
    expect(
      unit.where((word) => word.bookReferences.any(isIndex)),
      hasLength(16),
    );
    for (final (id, position, index, page) in const [
      ('l1u8_022', 1, 22, 212),
      ('bayna_scan_v1_401', 2, 30, 216),
      ('l1u8_017', 3, 17, 214),
      ('bayna_textbook_v1u8_004', 4, 31, 219),
      ('l1u8_027', 5, 27, 216),
      ('l1u8_004', 6, 32, 212),
      ('l1u8_004', 7, 33, 213),
      ('l1u8_004', 8, 4, 212),
      ('l1u8_001', 9, 1, 212),
      ('l1u8_016', 10, 16, 214),
      ('l1u8_005', 11, 5, 214),
      ('l1u7_019', 12, 34, 214),
      ('demo_new0', 13, 11, 212),
      ('l1u8_010', 14, 10, 216),
      ('demo7', 15, 35, 235),
      ('l1u8_007', 16, 7, 214),
      ('l1u8_018', 17, 18, 214),
      ('l1u4_006', 18, 36, 212),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => isIndex(ref) && ref['printed_glossary_position'] == position,
      );
      expect(ref['index'], index);
      expect(ref['printed_glossary_page'], 236);
      expect(ref['pdf_glossary_page'], 258);
      expect(ref['printed_lesson_page'], page - 22);
      expect(ref['pdf_lesson_page'], page);
      if (position == 11) {
        expect(word.synonyms, contains('صَيْدَلَانِيٌّ'));
      }
      if (position == 13) {
        expect(
          filterWordsByChapter(words, 1, 1).any((w) => w.id == id),
          isTrue,
        );
      }
      if (position == 15) {
        expect(ref['printed_headword'], 'طُلَّابٌ');
        expect(word.arabic, 'طَالِبٌ');
        expect(
          filterWordsByChapter(words, 1, 2).any((w) => w.id == id),
          isTrue,
        );
      }
      if (position == 17) {
        expect(
          word.additionalMeanings,
          anyElement(contains('بِتَشْغِيلِ الطَّائِرَاتِ')),
        );
      }
      if (position == 4) {
        expect(word.arabic, 'حَادِيَةَ عَشْرَةَ');
      }
      if (position == 8) {
        expect(word.bookReferences.where(isIndex).first['index'], 4);
        expect(word.bookReferences.where(isIndex), hasLength(3));
        expect(word.additionalMeanings, anyElement(startsWith('آلَةٌ')));
        expect(word.additionalMeanings, anyElement(startsWith('وَقْتٌ')));
        expect(
          filterWordsByChapter(words, 1, 4).any((other) => other.id == id),
          isTrue,
        );
      }
    }
  });
}
