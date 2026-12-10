import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index9(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 2 &&
    ref['chapter'] == 9 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 9 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 9);
    final refs = unit.expand((word) => word.bookReferences).where(index9);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(8, (i) => i + 1)));
    expect(unit.length, 37);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_080', 1, 23, 'أَحْرَارٌ'),
      ('bayna_scan_v1_096', 2, null, 'أَحَقُّ'),
      ('l3u09_024', 3, 22, 'إِخَاءٌ'),
      ('l4draft01_035', 4, 22, 'اِسْتِثْنَاءٌ'),
      ('bayna_print45_20261207_008', 5, 23, 'اِسْتَرْضَى / يَسْتَرْضِي'),
      ('bayna_print45_20261207_009', 6, 23, 'اِسْتَعْبَدَ / يَسْتَعْبِدُ'),
      ('bayna_scan_v1_330', 7, 23, 'أَشْفَقَ / يُشْفِقُ'),
      ('bayna_scan_v1_445', 8, null, 'أَعَزُّ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index9(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 384);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 184);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index9)).length, 8);
  });
}
