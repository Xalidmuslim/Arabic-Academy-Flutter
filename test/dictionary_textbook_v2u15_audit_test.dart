import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index15(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 15 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 15 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 15);
    final refs = unit.expand((word) => word.bookReferences).where(index15);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(10, (i) => i + 1)));
    expect(unit.length, 46);
    for (final (id, pos, pdf, headword) in [
      ('bayna_print01_restored_20261118_005', 1, 175, 'آبار'),
      ('bayna_scan_v1_081', 2, 175, 'إِحْراق'),
      ('bayna_scan_v1_130', 3, 183, 'أَخْطار'),
      ('l2u09_004', 4, 170, 'أَرْض'),
      ('l4draft04_034', 5, 183, 'أَزْمَة'),
      ('l2u16_024', 6, 183, 'اِسْتِهْلاك'),
      ('l3u15_023', 7, 183, 'إِسْراف'),
      ('bayna_scan_v1_314', 8, 183, 'أَشْجار'),
      ('bayna_scan_v1_462', 9, 183, 'أَعْمال'),
      ('l1u15_019', 10, 176, 'اِلْتِهاب'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => index15(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 435);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index15)).length, 10);
    final consumption = unit.singleWhere((w) => w.id == 'l2u16_024');
    expect(
      consumption.bookReferences.any(
        (ref) => ref['book'] == 2 && ref['chapter'] == 16,
      ),
      isTrue,
    );
    expect(
      unit.singleWhere((w) => w.id == 'l2u15_003').bookReferences.any(index15),
      isFalse,
    );
  });
}
