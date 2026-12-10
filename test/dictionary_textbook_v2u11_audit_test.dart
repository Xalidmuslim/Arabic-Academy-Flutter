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
    expect(byPosition.keys, unorderedEquals(List.generate(61, (i) => i + 1)));
    expect(unit.length, 91);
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
      ('l2u11_003', 20, 79, 'تَوْحِيد'),
      ('bayna_textbook_v2u11_021', 21, 83, 'جَنِين'),
      ('bayna_textbook_v2u11_022', 22, 87, 'حاسَبَ / يُحاسِبُ'),
      ('bayna_textbook_v2u11_023', 23, 74, 'حَقائِق'),
      ('bayna_textbook_v2u11_023', 24, 74, 'حَقِيقَة'),
      ('l1u13_022', 25, 87, 'دُخول'),
      ('l2u03_011', 26, 80, 'دَعْوَة'),
      ('l2u14_019', 27, 74, 'دَلِيل'),
      ('editorial_verbs_social_20261025_003', 28, 74, 'رَحَّبَ / يُرَحِّبُ'),
      ('l2u11_009', 29, 79, 'رُسُل'),
      ('bayna_textbook_v2u11_030', 30, 79, 'رَغْبَة'),
      ('bayna_scan_v1_222', 31, 87, 'رُكْن'),
      ('editorial_emotional_20261025_013', 32, 79, 'رَهْبَة'),
      ('bayna_textbook_v2u11_033', 33, 74, 'زَمان'),
      ('level1_topic1_041', 34, 74, 'سَأَلَ / يَسْأَلُ'),
      ('editorial_verbs_social_20261025_099', 35, 79, 'سَبَقَ / يَسْبِقُ'),
      ('l2u09_007', 36, 79, 'شُعُوب'),
      ('l1u12_028', 37, 87, 'شَمْس'),
      ('bayna_textbook_v2u11_038', 38, null, 'شَهادَتان'),
      ('bayna_textbook_v2u11_038', 39, 87, 'الشَّهادَتانِ'),
      ('bayna_textbook_v2u11_040', 40, 87, 'شَهْوَة'),
      ('ind_adjective_context_20261025_050', 41, 79, 'صالِحٌ'),
      ('bayna_textbook_v2u11_042', 42, 74, 'ضايق'),
      ('l2u14_030', 43, 79, 'ظُلْم'),
      ('bayna_textbook_v2u11_044', 44, 87, 'عَبْد'),
      ('l3u09_002', 45, 83, 'عَدْل'),
      ('bayna_textbook_v2u11_046', 46, 83, 'عَدِيدَة'),
      ('ind_noun_education_20261025_089', 47, 87, 'عَمُود'),
      ('bayna_textbook_v2u11_048', 48, 83, 'عَمِيقَة'),
      ('editorial_verbs_learning_20261025_006', 49, 74, 'فَهِمَ / يَفْهَمُ'),
      ('bayna_textbook_v2u11_050', 50, 87, 'قِيامَة'),
      ('l3u05_008', 51, 74, 'كُتّاب'),
      ('l4draft08_014', 52, 74, 'مُؤَرِّخ'),
      ('editorial_institution_20261025_b_007', 53, 74, 'مُحايِد'),
      ('bayna_textbook_v2u11_054', 54, null, 'مُرْسَل'),
      ('l3u03_015', 55, 79, 'مُساواة'),
      ('bayna_textbook_v2u11_056', 56, 74, 'مُعادٍ'),
      ('demo_new1', 57, 87, 'مِفْتاح'),
      ('bayna_textbook_v2u11_058', 58, 87, 'مَناسِك'),
      ('ind_adjective_context_20261025_044', 59, 83, 'مَوْجود'),
      ('level1_topic1_045', 60, 79, 'نَسَخَ / يَنْسَخُ'),
      ('l3u16_011', 61, 83, 'وَصْف'),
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
    expect(unit.where((word) => word.bookReferences.any(index11)).length, 58);
  });
}
