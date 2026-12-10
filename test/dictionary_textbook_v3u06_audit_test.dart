import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index6(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 6 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 6 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 6);
    final refs = unit.expand((word) => word.bookReferences).where(index6);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(19, (i) => i + 1)));
    expect(unit.length, 50);
    for (final (id, pos, pdf, headword) in [
      ('bayna_print01_restored_20261118_009', 1, 135, 'أَبْحَاثٌ'),
      ('bayna_scan_v1_029', 2, 135, 'إِثْرَاءٌ'),
      ('bayna_scan_v1_042', 3, 134, 'أَجَانِبُ'),
      ('bayna_textbook_v3u06_004', 4, 135, 'إِدَارِيٌّ'),
      ('bayna_scan_v1_220', 5, 135, 'أَرْقَامٌ'),
      ('l2u08_034', 6, 135, 'اسْتَحَقَّ / يَسْتَحِقُّ'),
      ('bayna_print50_20261207_008', 7, 135, 'اُضْطُرَّ / يُضْطَرُّ'),
      ('bayna_print53_20261207_003', 8, 135, 'اِفْتِقَارٌ'),
      ('l2u13_017', 9, 139, 'اِقْتِصَادٌ'),
      ('l1u13_011', 10, 135, 'أَكَّدَ / يُؤَكِّدُ'),
      ('l3u16_021', 11, 135, 'أَمَلٌ'),
      ('bayna_print60_20261207_004', 12, 135, 'اِنْعِدَامٌ'),
      ('bayna_print61_20261207_010', 13, 135, 'اِنْقَلَبَ / يَنْقَلِبُ'),
      ('bayna_print36_20261206_024', 14, 134, 'أَوْضَاعٌ'),
      ('bayna_print36_20261206_026', 15, 135, 'أَوْطَانٌ'),
      ('bayna_textbook_v3u06_016', 16, 135, 'تَفَاؤُلٌ'),
      ('bayna_textbook_v3u06_017', 17, 135, 'تَعْيِينٌ'),
      ('l4independent_20261025_b_013', 18, null, 'تَفَادَى / يَتَفَادَى'),
      ('bayna_textbook_v3u06_019', 19, 135, 'تَنْظِيمٌ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index6(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 174);
      expect(ref['pdf_glossary_page'], 201);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf - 26);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index6)).length, 19);
  });
}
