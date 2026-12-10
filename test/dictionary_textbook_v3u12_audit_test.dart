import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index12(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 2 &&
    ref['chapter'] == 12 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 12 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 12);
    final refs = unit.expand((word) => word.bookReferences).where(index12);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(10, (i) => i + 1)));
    expect(unit.length, 43);
    for (final (id, pos, pdf, headword) in [
      ('bayna_print02_restored_20261118_005', 1, 82, 'إِبْقَاءٌ'),
      ('editorial_daily_society_20261025_064', 2, 83, 'اِتِّفَاقٌ'),
      ('bayna_scan_v1_054', 3, 83, 'أَجْسَامٌ'),
      ('bayna_scan_v1_129', 4, 83, 'أَخْطَأَ / يُخْطِئُ'),
      ('bayna_scan_v1_131', 5, 82, 'إِخْفَاءٌ'),
      ('bayna_print09_13_restored_20261119_002', 6, 83, 'آذَى / يُؤْذِي'),
      ('bayna_scan_v1_448', 7, 83, 'أَعْصَابٌ'),
      ('bayna_scan_v1_465', 8, 82, 'أَعْمَقُ'),
      ('bayna_scan_v1_508', 9, null, 'أَفْرَجَ'),
      ('bayna_print56_20261207_018', 10, 82, 'اِمْتِنَاعٌ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index12(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 384);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 184);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index12)).length, 10);
  });
}
