import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index8(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 1 &&
    ref['chapter'] == 8 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level two Awards index preserves verified forms and IDs', () {
    final m = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (m['files'] as List)
          .cast<String>()
          .map((p) => File(p).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 8);
    final refs = unit.expand((word) => word.bookReferences).where(index8);
    expect(
      refs.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(50, (i) => i + 1)),
    );
    expect(unit.length, 76);
    expect(unit.where((word) => word.bookReferences.any(index8)).length, 47);
    final sira = unit.singleWhere(
      (word) => word.id == 'bayna_textbook_v2u08_025',
    );
    expect(
      sira.bookReferences
          .where(index8)
          .map((r) => r['printed_glossary_position']),
      unorderedEquals([25, 26]),
    );
    final general = unit.singleWhere(
      (word) => word.id == 'ind_adjective_context_20261025_033',
    );
    expect(
      general.bookReferences
          .where(index8)
          .map((r) => r['printed_glossary_position']),
      unorderedEquals([31, 32]),
    );

    final prize = unit.singleWhere((word) => word.id == 'l2u08_001');
    expect(
      prize.bookReferences
          .where(index8)
          .map((r) => r['printed_glossary_position']),
      unorderedEquals([14, 18]),
    );

    final value = unit.singleWhere((word) => word.id == 'l2u12_015');
    expect(
      value.additionalMeanings.any((meaning) => meaning.contains('مِنْ مَالٍ')),
      isTrue,
    );
    for (final (id, pos, pdf, headword) in [
      ('bayna_print40_20261207_012', 1, 205, 'اِجْتَمَعَ / يَجْتَمِعُ'),
      ('l1u7_011', 2, 205, 'اِخْتِبَارات'),
      ('bayna_textbook_v2u08_003', 3, 205, 'اِخْتِيار'),
      ('bayna_textbook_v2u08_004', 4, 196, 'أَسْعَدُ'),
      ('bayna_scan_v1_281', 5, 201, 'أَسْماء'),
      ('bayna_scan_v1_317', 6, 201, 'أَشْخاص'),
      ('bayna_scan_v1_452', 7, 0, 'أَعْظَم'),
      ('l2u08_029', 8, 205, 'أَعْلَنَ / يُعْلِنُ'),
      ('l4u09_024', 9, 205, 'اِمْتِياز'),
      ('bayna_print32_20261206_019', 10, 201, 'أَنْحاء'),
      ('bayna_print33_20261206_008', 11, 201, 'إِنْسانِيّة'),
      ('bayna_print61_20261207_005', 12, 201, 'اِنْقَسَمَ / يَنْقَسِمُ'),
      ('editorial_daily_travel_20261025_026', 13, 205, 'بِطاقَة'),
      ('l2u08_001', 14, 196, 'جائِزَة'),
      ('l1u12_021', 15, 205, 'جَمَعَ / يَجْمَعُ'),
      ('bayna_textbook_v2u08_016', 16, 201, 'جَوَائِزُ تَشْجِيعِيَّة'),
      ('bayna_textbook_v2u08_017', 17, 201, 'جَوَائِزُ تَقْدِيرِيَّة'),
      ('l2u08_001', 18, 196, 'جَوَائِز'),
      ('l1u3_011', 19, 201, 'خِدْمَة'),
      ('bayna_textbook_v2u08_020', 20, 201, 'دِرْع'),
      ('l2u11_012', 21, 196, 'دُعاء'),
      ('bayna_textbook_v2u08_022', 22, 209, 'ذَهَبِيّة'),
      ('editorial_verbs_home_20261025_059', 23, 196, 'رَفَعَ / يَرْفَعُ'),
      ('level1_topic1_027', 24, 205, 'زُمَلاء'),
      ('bayna_textbook_v2u08_025', 25, 196, 'السِّيرَةُ النَّبَوِيَّةُ'),
      ('bayna_textbook_v2u08_025', 26, 0, 'سِيرَة نَبَوِيّة'),
      ('l2u08_027', 27, 205, 'شَارَكَ / يُشَارِكُ'),
      ('ind_noun_commerce_20261026_075', 28, 201, 'شُروط'),
      ('bayna_textbook_v2u08_029', 29, 205, 'صِفات'),
      ('bayna_textbook_v2u08_030', 30, 205, 'طالِب مِثاليّ'),
      ('ind_adjective_context_20261025_033', 31, 0, 'عامّة'),
      ('ind_adjective_context_20261025_033', 32, 196, 'العامّة'),
      ('bayna_textbook_v2u08_033', 33, 196, 'عفَا اللَّه عَنْكَ'),
      ('bayna_textbook_v2u08_034', 34, 196, 'عفْوٌ'),
      ('l2u12_015', 35, 201, 'قِيمَة'),
      ('l2u08_008', 36, 201, 'لِجان'),
      ('bayna_textbook_v2u08_037', 37, 201, 'مُبْدِع'),
      ('bayna_textbook_v2u08_038', 38, 205, 'مَبْلَغ'),
      ('bayna_textbook_v2u08_039', 39, 205, 'مَحْبوب'),
      ('l2u08_004', 40, 196, 'مُسَابَقَة'),
      ('bayna_textbook_v2u08_041', 41, 201, 'مَشْهور'),
      ('bayna_textbook_v2u08_042', 42, 205, 'مَظْهَر'),
      ('l2u05_008', 43, 196, 'مَعْلومات'),
      ('bayna_textbook_v2u08_044', 44, 201, 'مُكافَأَة'),
      ('l2u05_025', 45, 209, 'مُلَخَّص'),
      ('l2u02_025', 46, 196, 'مُنافَسَة'),
      ('bayna_textbook_v2u08_047', 47, 201, 'مَنَحَ / يَمْنَحُ'),
      ('bayna_textbook_v2u08_048', 48, 209, 'مَوْلود'),
      ('bayna_textbook_v2u08_049', 49, 209, 'نالَ / يَنالُ'),
      ('bayna_textbook_v2u08_050', 50, 201, 'هَيْئَة'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (r) => index8(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref['index'], 34 + pos);
      expect(ref['printed_glossary_position'], pos);
      expect(ref['printed_glossary_page'], 201);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['printed_lesson_page'], pdf == 0 ? isNull : pdf - 28);
      expect(ref['pdf_lesson_page'], pdf == 0 ? isNull : pdf);
      expect(ref['printed_headword'], headword);
    }
  });
}
