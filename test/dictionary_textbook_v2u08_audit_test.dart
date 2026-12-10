import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index8(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 1 &&
    ref['chapter'] == 8 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level two Awards index preserves verified forms and IDs', () {
    final m = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (m['files'] as List)
          .cast<String>()
          .map((p) => File(p).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 8);
    final refs = unit.expand((word) => word.bookReferences).where(index8);
    expect(
      refs.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(6, (i) => i + 1)),
    );
    expect(unit.length, 40);
    expect(unit.where((word) => word.bookReferences.any(index8)).length, 6);
    for (final (id, pos, pdf, headword) in [
      ('bayna_print40_20261207_012', 1, 205, 'اِجْتَمَعَ / يَجْتَمِعُ'),
      ('l1u7_011', 2, 205, 'اِخْتِبَارات'),
      ('bayna_textbook_v2u08_003', 3, 205, 'اِخْتِيار'),
      ('bayna_textbook_v2u08_004', 4, 196, 'أَسْعَدُ'),
      ('bayna_scan_v1_281', 5, 201, 'أَسْماء'),
      ('bayna_scan_v1_317', 6, 201, 'أَشْخاص'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (r) => index8(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref['index'], 34 + pos);
      expect(ref['printed_glossary_position'], pos);
      expect(ref['printed_glossary_page'], 201);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['printed_lesson_page'], pdf == 0 ? isNull : pdf - 28);
      expect(ref['pdf_lesson_page'], pdf == 0 ? isNull : pdf);
      expect(ref['printed_headword'], headword);
    }
  });
}
