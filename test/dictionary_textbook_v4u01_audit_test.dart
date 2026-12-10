import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Fourth-level unit 1 cards preserve ID and distinguish printed and PDF pages',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final all = decodeAndMergeCorpora(
        (manifest['files'] as List)
            .map((p) => File(p as String).readAsStringSync())
            .toList(),
      );
      final unit = filterWordsByChapter(all, 4, 1);
      final officialPositions = [
        for (final word in unit)
          for (final ref in word.bookReferences)
            if (ref['book'] == 4 &&
                ref['part'] == 1 &&
                ref['chapter'] == 1 &&
                ref['source_type'] == 'print_textbook_index_position')
              ref['printed_glossary_position'] as int,
      ]..sort();
      expect(officialPositions, List<int>.generate(64, (i) => i + 1));
      for (final (id, pos, word) in const [
        ('bayna_scan_v1_058', 1, 'إِجْمَاعٌ'),
        ('bayna_textbook_v4u01_002', 2, 'آدَمُ'),
        ('bayna_print44_20261207_003', 3, 'اِزْدِيَادٌ'),
        ('bayna_print48_20261207_010', 4, 'اِسْتَنْشَقَ'),
        ('bayna_print09_13_restored_20261119_011', 5, 'أُسَرٌ'),
        ('bayna_scan_v1_293', 6, 'أَسْوَأُ'),
        ('bayna_scan_v1_373', 7, 'إِضَاعَةٌ'),
        ('bayna_scan_v1_379', 8, 'أَضْرَارٌ'),
        ('editorial_verbs_home_20261025_073', 9, 'أَظْهَرَ'),
        ('bayna_scan_v1_534', 10, 'أَفْوَاهٌ'),
        ('bayna_scan_v1_544', 11, 'أَقْدَمَ'),
        ('bayna_textbook_v4u01_012', 12, 'أَمْرِيكَا'),
        ('bayna_print57_20261207_006', 13, 'اِنْتِحَارٌ'),
        ('bayna_print33_20261206_003', 14, 'أَنْذَرَ'),
        ('bayna_textbook_v4u01_015', 15, 'أَنْفُسُكُمْ'),
        ('bayna_print34_20261206_012', 16, 'أَنْوَاعٌ'),
        ('bayna_print35_20261206_019', 17, 'أَوْبِئَةٌ'),
        ('bayna_textbook_v4u01_018', 18, 'بِسَبَبِ'),
        ('bayna_textbook_v4u01_019', 19, 'بَلْ'),
        ('bayna_textbook_v4u01_020', 20, 'بَنُو'),
        ('bayna_textbook_v4u01_021', 21, 'تَبْغٌ'),
        ('bayna_textbook_v4u01_022', 22, 'تَحْرِيمٌ'),
        ('bayna_textbook_v4u01_023', 23, 'تَدْخِينٌ'),
        ('bayna_textbook_v4u01_024', 24, 'تَعَارَضَ'),
        ('bayna_textbook_v4u01_025', 25, 'تَهْلُكَةٌ'),
        ('bayna_textbook_v4u01_026', 26, 'ثَبَتَ'),
        ('bayna_textbook_v4u01_027', 27, 'جَسِيمَةٌ'),
        ('bayna_textbook_v4u01_028', 28, 'جِنْسٌ'),
        ('l2u15_020', 29, 'حَرِيقٌ'),
        ('bayna_textbook_v4u01_030', 30, 'خَبَائِثُ'),
        ('l2u14_004', 31, 'خَطَرٌ'),
        ('l2u15_004', 32, 'دُخَانٌ'),
        ('bayna_textbook_v4u01_033', 33, 'دَخْلٌ'),
        ('bayna_textbook_v4u01_034', 34, 'دِعَايَاتٌ'),
        ('bayna_textbook_v4u01_035', 35, 'دُولَارٌ'),
        ('bayna_textbook_v4u01_036', 36, 'دُونَ'),
        ('bayna_textbook_v4u01_037', 37, 'سُبْحَانَهُ وَتَعَالَى'),
        ('bayna_textbook_v4u01_038', 38, 'سَجَائِرُ'),
        ('bayna_textbook_v4u01_039', 39, 'شَبَّ'),
        ('l2u12_001', 40, 'شَبَابٌ'),
        ('ind_noun_community_20261026_197', 41, 'شَيْخُوخَةٌ'),
        ('l2u01_002', 42, 'صِحَّةٌ'),
        ('bayna_textbook_v4u01_043', 43, 'صِغَارٌ'),
        ('bayna_textbook_v4u01_044', 44, 'ضِرَارٌ'),
        ('l4draft02_022', 45, 'ضَرَرٌ'),
        ('bayna_textbook_v4u01_046', 46, 'ضَرُورِيَّةٌ'),
        ('bayna_textbook_v4u01_047', 47, 'طِبْقًا'),
        ('bayna_textbook_v4u01_048', 48, 'طَيِّبَاتٌ'),
        ('bayna_textbook_v4u01_049', 49, 'عَالَمِيَّةٌ'),
        ('bayna_textbook_v4u01_050', 50, 'عَرَّضَ'),
        ('bayna_textbook_v4u01_051', 51, 'عُقَلَاءُ'),
        ('bayna_textbook_v4u01_052', 52, 'عِنْدَمَا'),
        ('bayna_textbook_v4u01_053', 53, 'قَتْلٌ'),
        ('bayna_textbook_v4u01_054', 54, 'لُوحِظَ'),
        ('bayna_textbook_v4u01_055', 55, 'مَالٌ'),
        ('bayna_textbook_v4u01_056', 56, 'مُتَصَاعِدٌ'),
        ('bayna_textbook_v4u01_057', 57, 'مُتَعَدٍّ'),
        ('bayna_textbook_v4u01_058', 58, 'مُجَاوِرُونَ'),
        ('l2u09_024', 59, 'مُجْتَمَعٌ'),
        ('bayna_textbook_v4u01_060', 60, 'مُدَخِّنٌ'),
        ('bayna_textbook_v4u01_061', 61, 'مُصِيبَةٌ'),
        ('l3u05_031', 62, 'نَشَرَ'),
        ('bayna_textbook_v4u01_063', 63, 'نَهْيٌ'),
        ('l2u10_019', 64, 'وَبَاءٌ'),
      ]) {
        final card = unit.singleWhere((w) => w.id == id);
        expect(card.arabic, word);
        final ref = card.bookReferences.singleWhere(
          (r) =>
              r['book'] == 4 &&
              r['chapter'] == 1 &&
              r['printed_glossary_position'] == pos,
        );
        expect(ref['printed_glossary_page'], 200);
        expect(ref['pdf_glossary_page'], 218);
        expect(ref['printed_lesson_page'], 3);
        expect(ref['pdf_lesson_page'], 21);
        if (pos == 15) expect(ref['printed_headword'], 'أَنْفُسَكُمْ');
        if (pos == 16) expect(ref['printed_headword'], 'أَنْوَاعِ');
      }
    },
  );
}
