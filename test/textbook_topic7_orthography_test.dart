import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study preserves distance and orthography cards under their existing IDs', () {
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
    const values = <String, (int, int, String)>{
      'demo20': (206, 6, 'قَرِيبٌ'),
      'demo21': (201, 1, 'بَعِيدَةٌ'),
      'ind_noun_education_20261025_123': (209, 1, 'فَتْحَةٌ'),
      'ind_noun_education_20261025_124': (209, 1, 'ضَمَّةٌ'),
      'ind_noun_education_20261025_125': (209, 1, 'كَسْرَةٌ'),
      'ind_noun_education_20261025_126': (209, 1, 'سُكُونٌ'),
      'l2u07_026': (210, 1, 'تَنْوِينٌ'),
    };
    final unit = catalog.topic(1, 7);
    expect(unit.length, greaterThanOrEqualTo(90));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final entry in values.entries) {
      final card = unit.singleWhere((w) => w.id == entry.key);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 &&
            r['part'] == 1 &&
            r['chapter'] == 7 &&
            r['source_type'] == 'print_textbook_lesson_word',
      );
      expect(ref['pdf_lesson_page'], entry.value.$1);
      expect(ref['printed_lesson_page'], entry.value.$1 - 22);
      expect(ref['printed_exercise_number'], entry.value.$2);
      expect(ref['printed_lesson_label'], entry.value.$3);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      if (entry.value.$1 >= 209) {
        expect(ref['verified_textbook_witness_type'], 'explicit_orthography_column_label');
      }
    }
    final tanwin = unit.singleWhere((w) => w.id == 'l2u07_026');
    final witness = tanwin.bookReferences.singleWhere((r) => r['book'] == 1 && r['chapter'] == 7);
    expect(witness['printed_tanwin_example_forms'], ['كِتَابٌ', 'كِتَابًا', 'كِتَابٍ']);
    expect(unit.any((w) => w.id == 'ind_noun_education_20261025_128'), isFalse);
    expect(unit.where((w) => w.arabic == 'تَنْوِينٌ'), hasLength(1));
  });
}
