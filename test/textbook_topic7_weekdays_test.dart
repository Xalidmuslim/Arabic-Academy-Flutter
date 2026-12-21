import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study includes six weekday labels and both reading targets', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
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
    expect(unit.length, greaterThanOrEqualTo(98));
    expect(catalog.coveredPositions(1, 7), 42);
    for (var day = 1; day <= 6; day++) {
      final card = unit.singleWhere((w) => w.id == 'l1u3_0${45 + day}');
      final ref = card.bookReferences.singleWhere(
        (r) => r['book'] == 1 && r['chapter'] == 7,
      );
      expect(ref['verified_textbook_witness_type'], 'explicit_weekday_label');
      expect(ref['weekday_position_in_panel'], day);
      expect(ref['calendar_choices_days'], day == 6 ? [6] : [5, 6]);
      expect(ref['pdf_lesson_page'], 200);
      expect(ref['printed_lesson_page'], 178);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
    }
    for (final (id, label, exercise) in [
      ('bayna_textbook_v2u03_060', 'الْمَسَاءِ', 5),
      ('l1u6_025', 'الْعِشَاءَ', 6),
    ]) {
      final card = unit.singleWhere((w) => w.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => r['book'] == 1 && r['chapter'] == 7,
      );
      expect(ref['printed_lesson_label'], label);
      expect(ref['pdf_lesson_page'], 206);
      expect(ref['printed_exercise_number'], exercise);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
    }
    expect(
      unit.any(
        (w) =>
            w.id == 'l1u3_052' &&
            w.bookReferences.any(
              (r) =>
                  r['book'] == 1 &&
                  r['chapter'] == 7 &&
                  r['pdf_lesson_page'] == 200 &&
                  r['verified_textbook_witness_type'] ==
                      'explicit_weekday_label',
            ),
      ),
      isFalse,
    );
  });
}
