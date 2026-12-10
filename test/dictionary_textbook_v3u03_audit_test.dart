import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index3(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 3 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 3 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 3);
    final refs = unit.expand((word) => word.bookReferences).where(index3);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(8, (i) => i + 1)));
    expect(unit.length, 40);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_001', 1, 70, 'أَبَاحَ / يُبِيحُ'),
      ('ind_adjective_character_20261025_056', 2, 69, 'اجْتِمَاعِيٌّ'),
      ('l4draft06_024', 3, 68, 'إِجْرَاء'),
      ('bayna_scan_v1_053', 4, 69, 'أَجْزَاء'),
      ('bayna_scan_v1_055', 5, 69, 'أَجْلِ (مِنْ أَجْلِ)'),
      ('bayna_scan_v1_101', 6, null, 'أَحَلَّ / يُحِلُّ'),
      ('bayna_print42_20261207_012', 7, 69, 'اخْتِلَاطٌ'),
      ('l3u03_033', 8, 68, 'اسْتَقَرَّ / يَسْتَقِرُّ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(index3);
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 173);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf - 26);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index3)).length, 8);
  });
}
