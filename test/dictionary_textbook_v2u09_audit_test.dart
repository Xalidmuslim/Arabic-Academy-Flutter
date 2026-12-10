import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index9(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 9 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 9 uses confirmed headwords, senses and source pages', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 9);
    final refs = unit.expand((word) => word.bookReferences).where(index9);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    for (final (id, pos, pdf, headword) in [
      ('l2u03_038', 1, 35, 'اِتَّفَقَ / يَتَّفِقُ'),
      ('bayna_scan_v1_115', 2, 31, 'أَخْبَار'),
      ('bayna_scan_v1_160', 3, 35, 'أَدَّى / يُؤَدِّي'),
      ('bayna_scan_v1_195', 4, 31, 'أَرْسَلَ / يُرْسِلُ'),
      ('bayna_print09_13_restored_20261119_014', 5, 39, 'أَسْرَعُ'),
      ('bayna_scan_v1_346', 6, 39, 'أَصِحَّاء'),
      ('bayna_scan_v1_493', 7, 39, 'أَغْنِيَاء'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(index9);
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 434);
      expect(ref['pdf_glossary_page'], 228);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    expect(
      words
          .singleWhere((word) => word.id == 'bayna_scan_v1_264')
          .bookReferences
          .where(index9),
      isEmpty,
    );
  });
}
