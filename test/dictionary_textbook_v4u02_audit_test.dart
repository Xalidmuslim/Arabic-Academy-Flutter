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
        expect(ref['printed_lesson_page'], 25);
        expect(ref['pdf_lesson_page'], 43);
      }
    },
  );
}
