import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Study includes four reading and time targets and two listening numbers',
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
      final catalog = TextbookCatalog(words);
      final unit = catalog.topic(1, 7);
      expect(unit.length, greaterThanOrEqualTo(110));
      expect(catalog.coveredPositions(1, 7), 42);
      for (final (label, pdf, ex) in [
        ('السَّاعَةَ', 205, 4),
        ('عَصْرًا', 205, 4),
        ('كِتَابًا', 205, 4),
        ('صَحِيفَةً', 205, 4),
        ('سِتَّةَ', 276, 4),
        ('سَبْعَ', 276, 4),
      ]) {
        final card = unit.singleWhere(
          (w) => w.bookReferences.any(
            (r) =>
                r['book'] == 1 &&
                r['chapter'] == 7 &&
                r['pdf_lesson_page'] == pdf &&
                r['printed_lesson_label'] == label,
          ),
        );
        final ref = card.bookReferences.singleWhere(
          (r) =>
              r['book'] == 1 &&
              r['chapter'] == 7 &&
              r['pdf_lesson_page'] == pdf &&
              r['printed_lesson_label'] == label,
        );
        expect(ref['printed_exercise_number'], ex);
        expect(ref.containsKey('printed_glossary_position'), isFalse);
        expect(ref['printed_lesson_page'], pdf - 22);
      }
    },
  );
}
