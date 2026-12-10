import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index5(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 5 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 5 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 5);
    final refs = unit.expand((word) => word.bookReferences).where(index5);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(8, (i) => i + 1)));
    expect(unit.length, 40);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_019', 1, 115, 'أَبْطَالٌ'),
      ('bayna_scan_v1_116', 2, null, 'أَخْبَرَ / يُخْبِرُ'),
      ('bayna_scan_v1_154', 3, 114, 'إِدْرَاكٌ'),
      ('bayna_scan_v1_332', 4, 115, 'أَشْكَالٌ'),
      ('bayna_scan_v1_426', 5, 115, 'أَعْجَبَ / يُعْجِبُ'),
      ('bayna_print54_20261207_015', 6, 114, 'اِكْتَسَبَ / يَكْتَسِبُ'),
      ('l2u05_017', 7, 115, 'اِنْتِبَاهٌ'),
      ('bayna_print57_20261207_011', 8, 114, 'اِنْتَزَعَ / يَنْتَزِعُ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index5(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 174);
      expect(ref['pdf_glossary_page'], 201);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf - 26);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index5)).length, 8);
  });
}
