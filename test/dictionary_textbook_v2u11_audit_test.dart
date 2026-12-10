import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index11(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 11 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 11 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 11);
    final refs = unit.expand((word) => word.bookReferences).where(index11);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(19, (i) => i + 1)));
    expect(unit.length, 54);
    for (final (id, pos, pdf, headword) in [
      ('l2u14_038', 1, 74, 'أَثْبَتَ / يُثْبِتُ'),
      ('bayna_scan_v1_120', 2, 79, 'آخِر'),
      ('bayna_scan_v1_222', 3, 87, 'أَرْكان'),
      ('bayna_scan_v1_246', 4, 83, 'أَسْباب'),
      ('l1u16_013', 5, 83, 'أَسْلَمَ / يُسْلِمُ'),
      ('editorial_verbs_social_20261025_066', 6, 84, 'أَعارَ / يُعِيرُ'),
      ('bayna_scan_v1_441', 7, 74, 'أَعْراق'),
      ('bayna_textbook_v1u15_011', 8, 79, 'الْباقِي'),
      ('l1u13_006', 9, 74, 'أَلْوان'),
      ('l2u11_023', 10, 83, 'أَمانَة'),
      ('l2u09_008', 11, null, 'أُمَّة'),
      ('bayna_print31_20261206_012', 12, 74, 'أُمِّيّ'),
      ('bayna_print61_20261207_003', 13, 79, 'اِنْقادَ / يَنْقادُ'),
      ('bayna_print37_20261206_002', 14, 87, 'أَوْقات'),
      ('bayna_print58_20261207_005', 15, 83, 'بِانْتِظام'),
      ('bayna_textbook_v2u11_016', 16, 79, 'بَشَر'),
      ('l2u10_018', 17, 79, 'بِيئات'),
      ('l2u08_030', 18, null, 'تَسَلَّمَ / يَتَسَلَّمُ'),
      ('bayna_textbook_v2u11_019', 19, 79, 'تَكَفَّلَ / يَتَكَفَّلُ'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => index11(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 434);
      expect(ref['pdf_glossary_page'], 228);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    final baki = unit.singleWhere(
      (word) => word.id == 'bayna_textbook_v1u15_011',
    );
    expect(
      baki.bookReferences.any(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 15 &&
            ref['printed_glossary_position'] == 11,
      ),
      isTrue,
    );
    expect(unit.where((word) => word.bookReferences.any(index11)).length, 19);
  });
}
