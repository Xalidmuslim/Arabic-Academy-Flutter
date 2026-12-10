import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index2(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 2 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 2 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 2);
    final refs = unit.expand((word) => word.bookReferences).where(index2);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(16, (i) => i + 1)));
    expect(unit.length, 49);
    for (final (id, pos, pdf, headword) in [
      ('bayna_print02_restored_20261118_011', 1, 49, 'أَتْقِيَاء'),
      ('l3u15_007', 2, 49, 'إِخْلَاصٌ'),
      ('bayna_scan_v1_141', 3, 49, 'أَخْيَارٌ'),
      ('bayna_scan_v1_144', 4, 49, 'آدَابُ الطَّرِيقِ'),
      ('bayna_scan_v1_156', 5, 48, 'أَدْعِيَةٌ'),
      ('bayna_scan_v1_167', 6, 49, 'أَذْكَارٌ'),
      ('bayna_print45_20261207_004', 7, 48, 'اِسْتَدْبَرَ / يَسْتَدْبِرُ'),
      (
        'editorial_verbs_social_20261025_005',
        8,
        48,
        'اِسْتَقْبَلَ / يَسْتَقْبِلُ',
      ),
      ('bayna_scan_v1_322', 9, 49, 'إِشْرَافٌ'),
      ('bayna_scan_v1_372', 10, 49, 'أَضَاعَ / يُضِيعُ'),
      ('bayna_scan_v1_513', 11, 49, 'إِفْشَاءُ السَّلَامِ'),
      ('bayna_textbook_v3u02_012', 12, 49, 'بَرَكَةٌ'),
      ('bayna_textbook_v3u02_013', 13, 48, 'بِضْعٌ'),
      ('l2u10_029', 14, null, 'تَجَنَّبَ / يَتَجَنَّبُ'),
      ('editorial_daily_education_20261025_011', 15, 49, 'تَمَارِينُ'),
      ('bayna_textbook_v3u02_016', 16, null, 'تَهَجَّدَ / يَتَهَجَّدُ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(index2);
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 173);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf - 26);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index2)).length, 16);
  });
}
