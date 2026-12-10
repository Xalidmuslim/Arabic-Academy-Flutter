import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index7(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 7 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 7 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 7);
    final refs = unit.expand((word) => word.bookReferences).where(index7);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(18, (i) => i + 1)));
    expect(unit.length, 45);
    for (final (id, pos, pdf, headword) in [
      ('l4draft05_016', 1, null, 'إِجْهَادٌ'),
      ('l3u07_006', 2, 154, 'أَحْلَامٌ'),
      ('editorial_verbs_learning_20261025_033', 3, 154, 'أَرْشَدَ / يُرْشِدُ'),
      ('l3u02_020', 4, 155, 'أَرَقٌ'),
      ('bayna_print45_20261207_006', 5, 154, 'اِسْتَرْخَى / يَسْتَرْخِي'),
      ('bayna_print46_20261207_006', 6, 155, 'اِسْتِغْرَاقٌ'),
      ('l3u07_004', 7, 154, 'اسْتِيقَاظٌ'),
      ('l2u06_021', 8, 155, 'إِنْتَاجٌ'),
      ('editorial_emotional_20261025_001', 9, 155, 'اِنْفِعَالٌ'),
      ('ind_adjective_context_20261025_051', 10, null, 'تَالِفٌ'),
      ('bayna_textbook_v3u07_011', 11, null, 'تَبَوَّلَ / يَتَبَوَّلُ'),
      ('l3u12_016', 12, 154, 'تَوَتُّرٌ'),
      ('bayna_textbook_v3u07_013', 13, 154, 'تَحَكُّمٌ'),
      ('l3u07_012', 14, 154, 'تَعَبٌ'),
      ('bayna_print55_20261207_009', 15, 154, 'اِلْتَفَّ / يَلْتَفُّ'),
      ('editorial_astronomy_20261025_032', 16, null, 'تَكْبِيرٌ'),
      ('editorial_verbs_social_20261025_051', 17, 154, 'تَمَنَّى / يَتَمَنَّى'),
      ('editorial_verbs_home_20261025_025', 18, 228, 'تَنَفَّسَ / يَتَنَفَّسُ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index7(r) && r['printed_glossary_position'] == pos,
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
    expect(unit.where((word) => word.bookReferences.any(index7)).length, 18);
  });
}
