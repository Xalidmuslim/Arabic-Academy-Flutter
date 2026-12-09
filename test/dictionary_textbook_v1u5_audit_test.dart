import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Food and drink index preserves matching forms and different senses',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final words = decodeAndMergeCorpora(
        (manifest['files'] as List<dynamic>)
            .cast<String>()
            .map((path) => File(path).readAsStringSync())
            .toList(),
      );
      final unit = filterWordsByChapter(words, 1, 5);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 1 &&
          ref['part'] == 1 &&
          ref['chapter'] == 5 &&
          ref['source_type'] == 'print_textbook_index_position';
      final indexed = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        indexed.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(7, (i) => i + 1)),
      );
      for (final (id, position, index, page) in const [
        ('l1u5_008', 1, 8, 133),
        ('l1u5_025', 2, 25, 132),
        ('bayna_print37_20261206_015', 3, 38, 139),
        ('editorial_time_20261026_004', 4, 39, 139),
        ('l1u5_014', 5, 14, 135),
        ('bayna_textbook_v1u4_009', 6, 40, 139),
        ('bayna_textbook_v1u1_013', 7, 41, 132),
      ]) {
        final word = unit.singleWhere((word) => word.id == id);
        final ref = word.bookReferences.singleWhere(isIndex);
        expect(ref['index'], index);
        expect(ref['printed_glossary_position'], position);
        expect(ref['printed_glossary_page'], 236);
        expect(ref['pdf_glossary_page'], 258);
        expect(ref['printed_lesson_page'], page - 22);
        expect(ref['pdf_lesson_page'], page);
        if (position == 4) {
          expect(word.meaning, startsWith('وَحْدَةٌ زَمَنِيَّةٌ'));
          expect(word.additionalMeanings, anyElement(startsWith('صِفَةٌ')));
        }
        if (position == 6) {
          expect(ref['printed_headword'], 'ثَالِثَةٌ');
          expect(
            word.bookReferences.any(
              (ref) =>
                  ref['book'] == 1 &&
                  ref['chapter'] == 4 &&
                  ref['printed_glossary_position'] == 9,
            ),
            isTrue,
          );
        }
        if (position == 7) {
          expect(ref['printed_headword'], 'ثَلَاثٌ');
          expect(
            word.bookReferences.any(
              (ref) =>
                  ref['book'] == 1 &&
                  ref['chapter'] == 1 &&
                  ref['printed_glossary_position'] == 13,
            ),
            isTrue,
          );
        }
      }
    },
  );
}
