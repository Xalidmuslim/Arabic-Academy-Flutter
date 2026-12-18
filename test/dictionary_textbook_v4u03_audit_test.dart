import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 3 separates printed index and reading witnesses', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 3);
    for (final (id, pos, exact, witness) in const [
      ('bayna_print40_20261207_003', 1, 'اتخذ / يَتَّخِذُ', true),
      ('bayna_scan_v1_076', 2, 'أَحَدُ', true),
      ('l1u3_032', 3, 'أراد / تُرِيدُ', true),
      ('bayna_scan_v1_216', 4, 'أَزْوَاج', true),
      ('l4independent_20261025_b_052', 5, 'استشار / يَسْتَشِيرَ', true),
      ('l1u6_012', 6, 'اسْتَطَاعَ / يَسْتَطِيعُ', true),
      ('editorial_verbs_social_20261025_064', 7, 'استغنى / يَسْتَغْنِي', true),
      ('editorial_verbs_social_20261025_038', 8, 'اطمأن / يَطْمَئِنُّ', true),
      ('bayna_textbook_v4u03_009', 9, 'اظْفَرْ', true),
      ('bayna_scan_v1_492', 10, 'أَغْنَى / يُغْنِي', true),
      ('bayna_textbook_v4u03_011', 11, 'أَمِنَ / يَأْمَنُ', true),
      ('bayna_print57_20261207_003', 12, 'انبغى / يَنْبَغِي', true),
      ('bayna_textbook_v4u03_013', 13, 'تَرِبَ / يَتْرَبُ', true),
      ('bayna_textbook_v4u03_014', 14, 'تَفَكَّر / يَتَفَكَّرُ', true),
      ('bayna_textbook_v4u03_015', 15, 'جَلّ / يَجِلُّ', true),
      ('bayna_textbook_v4u03_016', 16, 'جَلَال', true),
      ('bayna_textbook_v4u03_017', 17, 'حَافِظَاتُ', true),
      ('bayna_textbook_v4u03_018', 18, 'حَتَّى', true),
      ('bayna_print117_20261213_008', 19, 'حَسَب / يَحْسِبُ', false),
      ('l2u05_039', 20, 'حَفِظ / يَحْفَظُ', true),
      ('l2u03_005', 21, 'خَاطِبِ', true),
      ('l2u03_034', 22, 'خَطَب / يَخْطُبُ', true),
      ('bayna_textbook_v4u03_023', 23, 'خُطُوَاتِ', true),
      ('bayna_textbook_v4u03_024', 24, 'خُطْوَةٌ', true),
      ('bayna_textbook_v3u13_032', 25, 'خَلَقَ / يَخْلُقُ', true),
      ('l3u15_016', 26, 'خُلُق', true),
      ('bayna_textbook_v4u03_027', 27, 'ذُرِّيَّة', true),
      ('bayna_textbook_v4u03_028', 28, 'رَابِطَةٌ', true),
      ('bayna_textbook_v4u03_029', 29, 'رَبَّة', true),
      ('l2u03_002', 30, 'زَوْج', true),
      ('l2u03_033', 31, 'زَوَّج / يُزَوِّجُ', true),
      ('bayna_textbook_v4u03_032', 32, 'سَائِرِ', true),
      ('l1u3_029', 33, 'سَكَن / تَسْكُنُ', true),
      ('bayna_textbook_v4u03_034', 34, 'سَكَنٌ', true),
      ('bayna_textbook_v4u03_035', 35, 'سَما / يَسْمُو', true),
      ('bayna_textbook_v1u14_032', 36, 'شَعَر / يَشْعُرُ', true),
      ('bayna_textbook_v4u03_037', 37, 'صَالِحَة', true),
      ('bayna_textbook_v2u08_029', 38, 'صِفَة', true),
      ('l1u6_005', 39, 'طَيِّبَة', false),
      ('bayna_textbook_v4u03_040', 40, 'عَاقِلٌ', true),
      ('bayna_textbook_v4u03_041', 41, 'عَاقِلَة', true),
      ('bayna_textbook_v4u03_042', 42, 'عَامَل / تُعَامِلُ', true),
      ('bayna_textbook_v4u03_043', 43, 'عُثُور', true),
      ('bayna_textbook_v4u03_044', 44, 'عَرِيضٌ', true),
      ('bayna_textbook_v4u03_045', 45, 'غَيْب', true),
      ('l1u3_009', 46, 'فَضْلٌ', true),
      ('l1u4_013', 47, 'فَعَل / يَفْعَل', true),
      ('bayna_textbook_v4u03_048', 48, 'قَانِتَاتٌ', true),
      ('bayna_textbook_v4u03_049', 49, 'قَوَاعِد', true),
      ('demo30', 50, 'كَتَبَ / يَكْتُبُ', true),
      ('l3u09_005', 51, 'كَرَامَة', true),
      ('ind_adjective_character_20261025_073', 52, 'كَريم', true),
      ('bayna_textbook_v4u03_053', 53, 'كِلا', true),
      ('level1_topic1_026', 54, 'مِثال', true),
      ('l2u03_006', 55, 'مَخْطوبَةِ', true),
      ('bayna_textbook_v4u03_056', 56, 'مَخْلوقات', true),
      ('bayna_textbook_v4u03_057', 57, 'مَرْءُ', true),
      ('bayna_textbook_v4u03_058', 58, 'مَقْصودَة', true),
      ('bayna_textbook_v2u06_060', 59, 'مَنَعَ / يَمْنَعُ', true),
      ('l4draft06_029', 60, 'مُوافَقَة', true),
      ('l2u03_013', 61, 'مَوَدَّة', true),
      ('level1_topic1_032', 62, 'نَظَرَ / يَنْظُرَ', true),
      ('semantic_polysemy_20261025_026', 63, 'نَفْس', true),
      ('bayna_textbook_v4u03_064', 64, 'نِكاحِ', true),
      ('bayna_textbook_v4u03_065', 65, 'نُكِحَ / يُنْكَحُ', true),
      ('l4draft06_028', 66, 'وَثِيقَةٌ', true),
      ('bayna_textbook_v4u03_067', 67, 'وَدود', true),
      ('level1_topic1_036', 68, 'وَضَعَ / يَضَعٌ', true),
    ]) {
      final card = unit.singleWhere((w) => w.id == id);
      final ref = card.bookReferences.singleWhere(
        (ref) =>
            ref['source_type'] == 'print_textbook_index_position' &&
            ref['book'] == 4 &&
            ref['part'] == 1 &&
            ref['chapter'] == 3 &&
            ref['printed_glossary_position'] == pos,
      );
      expect(ref['printed_headword'], exact);
      expect(ref['printed_glossary_page'], 200);
      expect(ref['pdf_glossary_page'], 218);
      final pdf = {3: 77, 5: 83, 18: 78}[pos] ?? 65;
      expect(ref['printed_lesson_page'], witness ? pdf - 18 : null);
      expect(ref['pdf_lesson_page'], witness ? pdf : null);
    }
    final positions =
        unit
            .expand((word) => word.bookReferences)
            .where(
              (ref) =>
                  ref['source_type'] == 'print_textbook_index_position' &&
                  ref['book'] == 4 &&
                  ref['part'] == 1 &&
                  ref['chapter'] == 3,
            )
            .map((ref) => ref['printed_glossary_position'] as int)
            .toList()
          ..sort();
    expect(positions, [for (var pos = 1; pos <= 68; pos++) pos]);
  });
}
