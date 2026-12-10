import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index13(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 2 &&
    ref['chapter'] == 13 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 13 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 13);
    final refs = unit.expand((word) => word.bookReferences).where(index13);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(6, (i) => i + 1)));
    expect(unit.length, 36);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_015', 1, 108, 'أُبُوَّةٌ'),
      ('bayna_print03_restored_20261118_001', 2, 109, 'إِثْمٌ'),
      ('editorial_verbs_social_20261025_041', 3, 108, 'اِرْتَاحَ / يَرْتَاحُ'),
      ('editorial_verbs_learning_20261025_033', 4, 108, 'أَرْشَدَ / يُرْشِدُ'),
      ('bayna_print46_20261207_008', 5, 109, 'اِسْتِغْفَارٌ'),
      ('l2u12_008', 6, 109, 'اِسْتِقْلَالٌ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index13(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 385);
      expect(ref['pdf_glossary_page'], 201);
      expect(ref['printed_lesson_page'], pdf + 184);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index13)).length, 6);
  });
}
