import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index16(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 16 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 16 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 16);
    final refs = unit.expand((word) => word.bookReferences).where(index16);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(9, (i) => i + 1)));
    expect(unit.length, 48);
    for (final (id, pos, pdf, headword) in [
      ('bayna_textbook_v2u16_001', 1, 192, 'أَجْهِزَة كَهْرَبَائِيَّة'),
      ('bayna_scan_v1_066', 2, 193, 'أَجْهِزَة'),
      ('bayna_print41_20261207_004', 3, 205, 'اِحْتَجَبَ / يَحْتَجِبُ'),
      ('bayna_print42_20261207_005', 4, 197, 'اِحْتِيَاط'),
      ('bayna_print43_20261207_002', 5, 201, 'اِدَّعَى / يَدَّعِي'),
      ('bayna_print43_20261207_013', 6, 205, 'اِزْدَادَ / يَزْدَادُ'),
      ('bayna_print46_20261207_009', 7, 205, 'اِسْتِغْلَال'),
      ('bayna_print46_20261207_010', 8, 205, 'اِسْتَفَادَ / يَسْتَفِيدُ'),
      ('l2u16_039', 9, 192, 'اِسْتَهْلَكَ'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => index16(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 435);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index16)).length, 9);
    final consumption = unit.singleWhere((w) => w.id == 'l2u16_039');
    expect(consumption.bookReferences.singleWhere(index16)['index'], 39);
    expect(
      unit.singleWhere((w) => w.id == 'l2u16_013').bookReferences.any(index16),
      isFalse,
    );
  });
}
