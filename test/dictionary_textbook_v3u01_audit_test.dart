import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index1(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 1 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 1 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 1);
    final refs = unit.expand((word) => word.bookReferences).where(index1);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(7, (i) => i + 1)));
    expect(unit.length, 41);
    for (final (id, pos, pdf, headword) in [
      ('l2u14_038', 1, null, 'أَثْبَتَ / يُثْبِتُ'),
      ('bayna_textbook_v3u01_002', 2, null, 'الْأَحْرُفُ السَّبْعَةُ'),
      ('editorial_verbs_learning_20261025_007', 3, null, 'أَدْرَكَ / يُدْرِكُ'),
      ('bayna_print32_20261206_012', 4, 28, 'أَنْبِيَاءُ'),
      ('bayna_print33_20261206_004', 5, 28, 'أَنْزَلَ'),
      ('bayna_textbook_v3u01_006', 6, 28, 'إِنْس'),
      ('bayna_textbook_v3u01_007', 7, 29, 'بِوَاسِطَة'),
    ]) {
      final word = unit.singleWhere((w) => w.id == id);
      final ref = word.bookReferences.singleWhere(index1);
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 173);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf - 26);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index1)).length, 7);
  });
}
