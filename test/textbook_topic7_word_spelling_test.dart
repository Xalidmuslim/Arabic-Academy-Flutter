import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Study includes six separate spelling targets but not an inferred sense',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final catalog = TextbookCatalog(
        decodeAndMergeCorpora(
          (manifest['files'] as List<dynamic>)
              .cast<String>()
              .map((path) => File(path).readAsStringSync())
              .toList(),
        ),
      );
      final unit = catalog.topic(1, 7);
      expect(unit.length, greaterThanOrEqualTo(141));
      expect(catalog.coveredPositions(1, 7), 42);
      for (final (id, label, exercise, row, column) in [
        ('bayna_print236_right_top_20261215_473', 'علا', 2, 3, 1),
        ('l3u01_033', 'تلا', 2, 5, 1),
        ('l4u16_022', 'سلام', 3, 1, 2),
        ('bayna_print37_20261206_010', 'أوَّلا', 3, 1, 3),
        ('l1u3_019', 'ثَلاجة', 3, 1, 4),
        ('l1u6_001', 'الليل', 3, 2, 4),
      ]) {
        final card = unit.singleWhere((w) => w.id == id);
        final ref = card.bookReferences.singleWhere(
          (r) =>
              r['book'] == 1 &&
              r['chapter'] == 7 &&
              r['pdf_lesson_page'] == 207,
        );
        expect(ref['printed_lesson_page'], 185);
        expect(ref['printed_lesson_label'], label);
        expect(ref['printed_exercise_number'], exercise);
        expect(ref['printed_exercise_row'], row);
        expect(ref['printed_exercise_column'], column);
        expect(ref['attribution_note'], contains('no contextual sense'));
        expect(ref.containsKey('printed_glossary_position'), isFalse);
        expect(ref.containsKey('verified_lesson_phrase'), isFalse);
      }
    },
  );
}
