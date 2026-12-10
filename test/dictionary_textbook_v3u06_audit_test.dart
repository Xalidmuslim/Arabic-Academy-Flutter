import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index6(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 6 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 6 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 6);
    final refs = unit.expand((word) => word.bookReferences).where(index6);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(9, (i) => i + 1)));
    expect(unit.length, 40);
    for (final (id, pos, pdf, headword) in [
      ('bayna_print01_restored_20261118_009', 1, 135, 'أَبْحَاثٌ'),
      ('bayna_scan_v1_029', 2, 135, 'إِثْرَاءٌ'),
      ('bayna_scan_v1_042', 3, 134, 'أَجَانِبُ'),
      ('bayna_textbook_v3u06_004', 4, 135, 'إِدَارِيٌّ'),
      ('bayna_scan_v1_220', 5, 135, 'أَرْقَامٌ'),
      ('l2u08_034', 6, 135, 'اسْتَحَقَّ / يَسْتَحِقُّ'),
      ('bayna_print50_20261207_008', 7, 135, 'اُضْطُرَّ / يُضْطَرُّ'),
      ('bayna_print53_20261207_003', 8, 135, 'اِفْتِقَارٌ'),
      ('l2u13_017', 9, 139, 'اِقْتِصَادٌ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index6(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 174);
      expect(ref['pdf_glossary_page'], 201);
      expect(ref['printed_lesson_page'], pdf - 26);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index6)).length, 9);
  });
}
