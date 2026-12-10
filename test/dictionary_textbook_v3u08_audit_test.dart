import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index8(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 8 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 8 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 8);
    final refs = unit.expand((word) => word.bookReferences).where(index8);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(18, (i) => i + 1)));
    expect(unit.length, 50);
    for (final (id, pos, pdf, headword) in [
      ('l3u04_033', 1, 174, 'اِتَّبَعَ / يَتَّبِعُ'),
      ('bayna_scan_v1_148', 2, 174, 'أَدَامَ / يُدِيمُ'),
      ('bayna_scan_v1_168', 3, 175, 'أَذْكِيَاءُ'),
      (
        'editorial_verbs_social_20261025_046',
        4,
        175,
        'اِسْتَحْيَا / يَسْتَحْيِي',
      ),
      ('level1_topic1_035', 5, 175, 'أَشَارَ / يُشِيرُ'),
      ('l3u12_012', 6, 175, 'اعْتِذَارٌ'),
      ('bayna_textbook_v3u08_007', 7, null, 'أَلَّا'),
      ('bayna_print30_20261206_007', 8, 174, 'أَمَرَ / يَأْمُرُ'),
      ('bayna_print31_20261206_013', 9, 174, 'أَمِيرٌ'),
      ('bayna_print33_20261206_014', 10, 174, 'أَنْشَدَ / يُنْشِدُ'),
      ('bayna_print62_20261207_006', 11, null, 'اِهْتَدَى / يَهْتَدِي'),
      ('bayna_textbook_v3u08_012', 12, null, 'بَرَدَ'),
      ('editorial_verbs_home_20261025_021', 13, 175, 'بَكَى / يَبْكِي'),
      ('bayna_textbook_v3u08_014', 14, 175, 'تَفَاهَةٌ'),
      ('bayna_textbook_v3u08_015', 15, 174, 'تَمَالَكَ / يَتَمَالَكُ'),
      ('bayna_textbook_v3u08_016', 16, null, 'ثَنَى'),
      ('bayna_textbook_v3u08_017', 17, null, 'جَارِيَةٌ'),
      ('bayna_textbook_v3u08_018', 18, 175, 'جَمَاعَةٌ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index8(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 174);
      expect(ref['pdf_glossary_page'], 201);
      expect(
        ref['printed_lesson_page'],
        pdf == null ? null : pdf - (pdf == 228 ? 27 : 26),
      );
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index8)).length, 18);
  });
}
