import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Fourth-level unit 2 keeps existing headwords and their official positions',
    () {
      final manifest = jsonDecode(
        File('assets/data/corpus_manifest.json').readAsStringSync(),
      );
      final all = decodeAndMergeCorpora(
        (manifest['files'] as List)
            .map((p) => File(p as String).readAsStringSync())
            .toList(),
      );
      final unit = filterWordsByChapter(all, 4, 2);
      final auditedPositions =
          unit
              .expand((word) => word.bookReferences)
              .where(
                (ref) =>
                    ref['source_type'] == 'print_textbook_index_position' &&
                    ref['book'] == 4 &&
                    ref['part'] == 1 &&
                    ref['chapter'] == 2,
              )
              .map((ref) => ref['printed_glossary_position'] as int)
              .toList()
            ..sort();
      expect(auditedPositions, List<int>.generate(67, (i) => i + 1));
      for (final (id, pos, exact) in const [
        ('bayna_print01_restored_20261118_003', 1, 'إِبَاحَة'),
        ('bayna_print39_20261207_003', 2, 'ابْتَغَى'),
        ('bayna_print01_restored_20261118_011', 3, 'الْأَبْدَانُ'),
        ('bayna_textbook_v4u02_004', 4, 'أَبْكَار'),
        ('bayna_scan_v1_014', 5, 'الْإِبِلِ'),
        ('bayna_textbook_v4u02_006', 6, 'أَتْرَاب'),
        ('bayna_scan_v1_040', 7, 'أَجَازَ / تُجِيزُ'),
        ('l3u15_010', 8, 'الاجْتِهَادِ'),
        ('bayna_textbook_v4u02_009', 9, 'الْآخَرِينَ'),
        ('bayna_scan_v1_139', 10, 'الْأُخُوَّةِ'),
        ('l2u13_018', 11, 'اسْتِثْمَارَ'),
        ('bayna_scan_v1_297', 12, 'أُسْوَةٌ'),
        ('l2u06_027', 13, 'أَصْنَعُ'),
        ('bayna_scan_v1_376', 14, 'إِضْحَاكِ'),
        ('bayna_scan_v1_377', 15, 'أضحك / يُضْحِكَ'),
        ('editorial_verbs_social_20261025_030', 16, 'أعان / يُعِينَ'),
        ('bayna_textbook_v3u16_044', 17, 'أَقْدَارِ'),
        ('bayna_textbook_v4u02_018', 18, 'الْأَلْقَابِ'),
        ('bayna_print57_20261207_002', 19, 'امْرَأَةً'),
        ('bayna_print35_20261206_002', 20, 'أهدر / تُهْدَرَ'),
        ('l3u10_022', 21, 'إِيذَاءِ'),
        ('bayna_textbook_v4u02_022', 22, 'بَاطِلٍ'),
        ('bayna_textbook_v4u02_023', 23, 'تَبَعًا'),
        ('bayna_textbook_v4u02_024', 24, 'تَخَلَّفَ / يَتَخَلَّفَ'),
        ('l2u11_030', 25, 'تصدق / يَتَصَدَّقَ'),
        ('bayna_textbook_v4u02_026', 26, 'تَعَالِيمُ'),
        ('bayna_textbook_v4u02_027', 27, 'تَغَلَّبَ / يَتَغَلَّبُ'),
        ('bayna_textbook_v4u02_028', 28, 'تمازح / يَتَمَازَحُ'),
        ('bayna_textbook_v4u02_029', 29, 'تَنَابَزَ / يَتَنَابَزُ'),
        ('l2u08_016', 30, 'جُهْدِ'),
        ('bayna_textbook_v4u02_031', 31, 'حَامِل'),
        ('bayna_textbook_v4u02_032', 32, 'حَسَنَةٌ'),
        ('l2u03_021', 33, 'حَقّ'),
        ('bayna_textbook_v4u02_034', 34, 'دَاعَبَ / يُدَاعِبُ'),
        ('bayna_textbook_v4u02_035', 35, 'رِضْوَانُ'),
        ('bayna_textbook_v4u02_036', 36, 'رُوحِيَّة'),
        ('l3u04_031', 37, 'رُوِيَ'),
        ('bayna_textbook_v4u02_038', 38, 'سَأَم'),
        ('l3u08_010', 39, 'سُخْرِيَة'),
        ('bayna_textbook_v4u02_040', 40, 'طَرَائِف'),
        ('bayna_textbook_v4u02_041', 41, 'عَابِث'),
        ('bayna_textbook_v4u02_042', 42, 'عَجُوز'),
        ('bayna_textbook_v4u02_043', 43, 'عُرُب'),
        ('bayna_textbook_v4u02_044', 44, 'عَسَى'),
        ('bayna_textbook_v4u02_045', 45, 'عَنَاصِرُ'),
        ('bayna_textbook_v4u02_046', 46, 'عَوَامِل'),
        ('bayna_textbook_v4u02_047', 47, 'فُلَان'),
        ('l3u11_020', 48, 'قَوْل'),
        ('bayna_textbook_v4u02_049', 49, 'قَوْمٌ'),
        ('bayna_textbook_v3u05_025', 50, 'قِيَم'),
        ('bayna_textbook_v4u02_051', 51, 'كَذِب'),
        ('bayna_textbook_v4u02_052', 52, 'لَاهِي'),
        ('bayna_textbook_v4u02_053', 53, 'لمز / يَلْمِز'),
        ('bayna_textbook_v4u02_054', 54, 'لَهْو'),
        ('l3u04_028', 55, 'مُبَاحِ'),
        ('bayna_textbook_v4u02_056', 56, 'مُدَاعَبَة'),
        ('l3u08_008', 57, 'مَرَح'),
        ('l3u08_004', 58, 'مُزَاح'),
        ('l3u08_030', 59, 'مزح / يَمْزَحُ'),
        ('bayna_textbook_v4u02_060', 60, 'مَزِيدٍ'),
        ('bayna_textbook_v4u02_061', 61, 'مَشْرُوعَةِ'),
        ('l2u07_019', 62, 'مَعْنَى'),
        ('bayna_textbook_v4u02_063', 63, 'ملّ / يَمَلُّ'),
        ('bayna_textbook_v4u02_064', 64, 'مُنْتَشِرَة'),
        ('bayna_textbook_v4u02_065', 65, 'نُوقُ'),
        ('bayna_textbook_v4u02_066', 66, 'وَرَاء'),
        ('bayna_textbook_v4u02_067', 67, 'وَيْلٌ'),
      ]) {
        final card = unit.singleWhere((w) => w.id == id);
        final ref = card.bookReferences.singleWhere(
          (r) =>
              r['source_type'] == 'print_textbook_index_position' &&
              r['book'] == 4 &&
              r['chapter'] == 2 &&
              r['printed_glossary_position'] == pos,
        );
        expect(ref['printed_headword'], exact);
        expect(ref['printed_glossary_page'], 200);
        expect(ref['pdf_glossary_page'], 218);
        expect(ref['printed_lesson_page'], pos == 61 ? null : 25);
        expect(ref['pdf_lesson_page'], pos == 61 ? null : 43);
      }
    },
  );
}
