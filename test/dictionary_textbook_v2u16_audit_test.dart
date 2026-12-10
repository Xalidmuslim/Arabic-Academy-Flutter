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
    expect(byPosition.keys, unorderedEquals(List.generate(61, (i) => i + 1)));
    expect(unit.length, 93);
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
      ('editorial_daily_society_20261025_042', 10, 201, 'أَسْعَار'),
      ('bayna_scan_v1_284', 11, 197, 'أَسْمِدَة'),
      ('l2u16_017', 12, 192, 'إِضَاءَة'),
      ('l1u7_002', 13, 205, 'أَلْوَاح'),
      (
        'editorial_verbs_nature_20261025_056',
        14,
        192,
        'اِنْخَفَضَ / يَنْخَفِضُ',
      ),
      ('bayna_textbook_v2u16_015', 15, 197, 'بَرْمِيل'),
      ('bayna_textbook_v2u16_016', 16, 197, 'بِلَاسْتِيك'),
      ('bayna_textbook_v2u16_017', 17, 192, 'تَبْذِير'),
      ('editorial_daily_food_20261025_020', 18, 206, 'تَبْرِيد'),
      ('bayna_textbook_v2u16_019', 19, 197, 'تَجْمِيل'),
      ('bayna_textbook_v2u16_020', 20, 205, 'تَدْفِئَة'),
      ('editorial_daily_food_20261025_019', 21, 205, 'تَسْخِين'),
      ('bayna_textbook_v2u16_022', 22, 205, 'تَوْلِيد'),
      ('bayna_textbook_v2u16_023', 23, null, 'جَدَّدَ / يُجَدِّدُ'),
      ('l2u05_032', 24, 192, 'جَرَّبَ / يُجَرِّبُ'),
      ('editorial_culinary_20261026_058', 25, 192, 'خَلَّاط'),
      ('bayna_textbook_v2u16_026', 26, 201, 'دُوَل صِناعِيَّة'),
      ('bayna_textbook_v2u16_027', 27, 201, 'دُوَل مُنْتِجَة'),
      ('bayna_textbook_v2u16_028', 28, 201, 'ذَنْب'),
      ('bayna_textbook_v2u16_029', 29, 197, 'الذَّهَبُ الْأَسْوَدُ'),
      ('bayna_textbook_v2u16_030', 30, 197, 'سَجَّاد'),
      ('ind_noun_transport_20261026_079', 31, 197, 'شَاحِنَات'),
      ('bayna_textbook_v2u16_032', 32, null, 'الشَّرْقُ الْأَوْسَطُ'),
      ('l2u09_025', 33, 204, 'صَدَّرَ / يُصَدِّرُ'),
      ('bayna_textbook_v2u16_034', 34, null, 'ضَاعَفَ / يُضَاعِفُ'),
      ('l4u10_025', 35, 201, 'ضَرَائِب'),
      ('ind_noun_environment_20261026_131', 36, 205, 'طَاقَة شَمْسِيَّة'),
      ('l2u12_017', 37, 197, 'طَاقَة'),
      ('l1u3_042', 38, 193, 'طَبَخَ / يَطْبُخُ'),
      ('bayna_textbook_v2u05_050', 39, 192, 'عَجَب (لَا عَجَبَ)'),
      ('bayna_textbook_v2u16_040', 40, 192, 'غَسَّالَة'),
      ('editorial_daily_society_20261025_050', 41, 192, 'فَاتُورَة'),
      ('bayna_textbook_v2u16_042', 42, 205, 'فَحْم حَجَرِيّ'),
      ('editorial_verbs_nature_20261025_008', 43, 201, 'قَفَزَ / يَقْفِزُ'),
      ('l2u16_002', 44, 192, 'كَهْرَبَاء'),
      ('ind_adjective_cognition_20261025_083', 45, 197, 'مَحْدُود'),
      ('ind_noun_transport_20261026_078', 46, 201, 'مَحَطَّات وُقُود'),
      ('bayna_textbook_v2u16_047', 47, 192, 'مِذْيَاع'),
      ('bayna_textbook_v2u16_048', 48, 192, 'مُسْتَجِيب'),
      ('bayna_textbook_v2u16_049', 49, 197, 'مُسْتَحْضَرَاتُ تَجْمِيل'),
      ('bayna_textbook_v2u16_050', 50, 205, 'مُشْمِسَة'),
      ('l2u05_006', 51, 205, 'مَصَادِرُ'),
      ('l2u05_006', 52, 205, 'مَصْدَر'),
      ('bayna_textbook_v2u16_053', 53, 201, 'مَعْرُوض'),
      ('l2u10_006', 54, 192, 'مِكْنَسَة'),
      ('editorial_daily_society_20261025_041', 55, 197, 'مُنْتَجَات'),
      ('editorial_textiles_20261025_088', 56, 197, 'مَنْسُوجَات'),
      ('editorial_textiles_20261025_101', 57, 197, 'مُنَظِّفَات'),
      ('l4u10_001', 58, 192, 'مِيزَانِيَّة'),
      ('editorial_astronomy_20261025_005', 59, 205, 'نَجْم'),
      ('l2u16_038', 60, 197, 'وَفَّرَ / يُوَفِّرُ'),
      ('l2u16_004', 61, 197, 'وَقُود'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => index16(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 435);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index16)).length, 60);
    final source = unit.singleWhere((w) => w.id == 'l2u05_006');
    expect(
      source.bookReferences
          .where(index16)
          .map((r) => r['printed_glossary_position']),
      unorderedEquals([51, 52]),
    );
    expect(
      source.bookReferences.any((r) => r['book'] == 2 && r['chapter'] == 5),
      isTrue,
    );
    expect(
      unit
          .singleWhere((w) => w.id == 'l2u16_038')
          .bookReferences
          .singleWhere(index16)['index'],
      38,
    );
    expect(
      unit
          .singleWhere((w) => w.id == 'l2u16_004')
          .bookReferences
          .singleWhere(index16)['index'],
      4,
    );
    final energy = unit.singleWhere((w) => w.id == 'l2u12_017');
    expect(energy.bookReferences.singleWhere(index16)['index'], 1);
    final board = unit.singleWhere((w) => w.id == 'l1u7_002');
    expect(board.bookReferences.singleWhere(index16)['index'], 29);
    final consumption = unit.singleWhere((w) => w.id == 'l2u16_039');
    expect(consumption.bookReferences.singleWhere(index16)['index'], 39);
    expect(
      unit.singleWhere((w) => w.id == 'l2u16_013').bookReferences.any(index16),
      isFalse,
    );
  });
}
