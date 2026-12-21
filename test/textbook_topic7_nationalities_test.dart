import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study counts only independently attested nationality forms', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final catalog = TextbookCatalog(words);
    const values = <String, (int, String)>{
      'bayna_textbook_v1u1_lesson_95': (203, 'بَاكِسْتَانِيَّةٌ'),
      'bayna_textbook_v1u1_lesson_96': (203, 'تُرْكِيَّةٌ'),
      'bayna_textbook_v1u1_lesson_97': (203, 'مِصْرِيَّةٌ'),
      'bayna_textbook_v1u1_lesson_98': (188, 'سُورِيَّةٌ'),
      'ch1_61': (203, 'سُورِيٌّ'),
      'bayna_textbook_v1u7_lesson_malaysian': (203, 'مَالِيزِيٌّ'),
      'bayna_textbook_v1u7_lesson_saudi_f': (188, 'سَعُودِيَّةٌ'),
    };
    final unit = catalog.topic(1, 7);
    expect(unit.length, greaterThanOrEqualTo(83));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final entry in values.entries) {
      final card = unit.singleWhere((w) => w.id == entry.key);
      expect(card.arabic, entry.value.$2);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 &&
            r['part'] == 1 &&
            r['chapter'] == 7 &&
            r['source_type'] == 'print_textbook_lesson_word',
      );
      expect(ref['pdf_lesson_page'], entry.value.$1);
      expect(ref['printed_lesson_page'], entry.value.$1 - 22);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      expect(ref['textbook_confirmation_scope'], 'independent_nisba');
      expect(card.synonyms, isEmpty);
      expect(card.antonyms, isEmpty);
      if (entry.value.$1 == 188) {
        expect(ref['additional_verified_lesson_pdf_page'], 189);
      }
    }
    expect(unit.any((w) => w.arabic == 'مَالِيزِيَّةٌ'), isFalse);
    expect(unit.any((w) => w.arabic == 'سَعُودِيٌّ'), isFalse);
  });
}
