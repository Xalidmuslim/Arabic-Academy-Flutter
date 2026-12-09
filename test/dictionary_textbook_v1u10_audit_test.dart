import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Weather index distinguishes forms and preserves original identities', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 10);
    bool isIndex(Map<String, dynamic> ref) =>
        ref['book'] == 1 &&
        ref['chapter'] == 10 &&
        ref['part'] == 2 &&
        ref['source_type'] == 'print_textbook_index_position';
    final refs = unit.expand((word) => word.bookReferences).where(isIndex);
    expect(
      refs.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(16, (i) => i + 1)),
    );
    for (final (id, pos, ix, pdf) in const [
      ('l1u10_034', 1, 34, 54),
      ('bayna_scan_20261114_005', 2, 40, 57),
      ('l1u10_024', 3, 24, 50),
      ('l1u10_013', 4, 13, 52),
      ('bayna_textbook_v1u10_005', 5, 41, 50),
      ('l1u10_018', 6, 18, 54),
      ('bayna_textbook_v1u10_007', 7, 42, 54),
      ('l1u10_029', 8, 29, 50),
      ('l1u10_021', 9, 21, 57),
      ('bayna_textbook_v1u10_010', 10, 43, 52),
      ('l1u10_027', 11, 27, 50),
      ('l1u10_030', 12, 30, 52),
      ('l1u10_001', 13, 1, 50),
      ('l1u10_012', 14, 12, 52),
      ('bayna_textbook_v1u10_015', 15, 44, 54),
      ('l1u10_033', 16, 33, 54),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref['index'], ix);
      expect(ref['printed_glossary_page'], 475);
      expect(ref['pdf_glossary_page'], 259);
      expect(ref['printed_lesson_page'], pdf + 216);
      expect(ref['pdf_lesson_page'], pdf);
      if (pos == 3) {
        expect(ref['printed_headword'], 'أَمْطَرَ / تُمْطِرُ');
      }
      if (pos == 7) {
        expect(word.arabic, 'بَرْدٌ');
        expect(word.antonyms, contains('حَرٌّ'));
        expect(words.any((item) => item.arabic == 'بَرَدٌ'), isTrue);
      }
    }
  });
}
