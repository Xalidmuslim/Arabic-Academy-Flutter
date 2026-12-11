import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Fourth-level unit 9 preserves the all sixty-one original positions',
    () {
      final manifest = jsonDecode(
        File('assets/data/corpus_manifest.json').readAsStringSync(),
      );
      final words = decodeAndMergeCorpora(
        (manifest['files'] as List)
            .map((path) => File(path as String).readAsStringSync())
            .toList(),
      );
      final unit = filterWordsByChapter(words, 4, 9);
      final expected = <String>[
        'bayna_print02_restored_20261118_007',
        'bayna_scan_v1_023',
        'bayna_scan_v1_161',
        'bayna_scan_v1_333',
        'bayna_scan_v1_395',
        'ind_adjective_context_20261025_057',
        'bayna_scan_v1_553',
        'l2u11_034',
        'l2u08_007',
        'bayna_print34_20261206_007',
        'bayna_print36_20261206_018',
        'bayna_textbook_v4u09_012',
        'editorial_daily_food_20261025_059',
        'bayna_textbook_v4u09_014',
        'l2u09_010',
        'bayna_textbook_v4u09_016',
        'bayna_textbook_v4u09_017',
        'bayna_textbook_v4u09_018',
        'l2u16_025',
        'semantic_polysemy_20261025_053',
        'editorial_verbs_home_20261025_064',
        'bayna_textbook_v4u09_022',
        'bayna_textbook_v4u09_023',
        'bayna_textbook_v4u09_024',
        'bayna_textbook_v3u02_023',
        'bayna_textbook_v4u09_026',
        'editorial_verbs_nature_20261025_001',
        'bayna_textbook_v4u09_028',
        'bayna_textbook_v4u09_029',
        'bayna_textbook_v4u09_030',
        'bayna_textbook_v4u09_031',
        'bayna_textbook_v4u09_032',
        'bayna_textbook_v4u09_033',
        'bayna_textbook_v4u09_034',
        'bayna_textbook_v4u09_035',
        'bayna_textbook_v4u09_036',
        'bayna_textbook_v4u09_037',
        'bayna_textbook_v4u09_038',
        'l2u11_032',
        'bayna_textbook_v4u09_040',
        'bayna_textbook_v4u09_041',
        'editorial_verbs_social_20261025_049',
        'bayna_textbook_v4u09_043',
        'bayna_textbook_v4u09_044',
        'editorial_daily_education_20261025_010',
        'bayna_textbook_v4u09_046',
        'l4draft08_009',
        'bayna_textbook_v4u09_048',
        'ind_adjective_cognition_20261025_078',
        'bayna_textbook_v4u09_050',
        'bayna_textbook_v4u09_051',
        'editorial_daily_society_20261025_035',
        'bayna_textbook_v4u09_053',
        'bayna_textbook_v4u09_054',
        'bayna_textbook_v4u09_055',
        'bayna_textbook_v4u09_056',
        'bayna_textbook_v4u09_057',
        'bayna_textbook_v4u09_058',
        'bayna_textbook_v4u09_059',
        'editorial_textiles_20261025_046',
        'bayna_textbook_v4u09_061',
      ];
      final exact = [
        'آتِيَةٌ',
        'أثار / يُثيرُ',
        'الأَديانِ',
        'أشمَلَ',
        'أطْرافِ',
        'اقتِصادِيّ',
        'أقْصى',
        'آمَنَ',
        'الإنجاز',
        'أنْماطَ',
        'أوسَعَ',
        'تَضَمّنَ / تَتَضَمّنُ',
        'تخَزينِ',
        'تِقانَةِ',
        'تَقَدُّم',
        'تَقْسيمِ',
        'تَنافُس',
        'تَنَكّرَ / يَتَنَكّرُ',
        'تَوْفيرِ',
        'حِساب',
        'حَمَلَ / يَحْمِلُ',
        'دِفاعُ',
        'رأسِماليِّ',
        'رافِض',
        'رَحِمَ / يَرْحَمُ',
        'سائِدُ',
        'سار / يَسيرُ',
        'سَلْبِيّ',
        'سِلَعَ',
        'سِياسِيّ',
        'صِراع',
        'ضُعَفاء',
        'عادى / يُعَادي',
        'عَلاقات',
        'عَلْمانِيّة',
        'عِمالَة',
        'غَرْبِيّةِ',
        'غَزْو',
        'غَفَرَ / يَغْفِرُ',
        'كارِه',
        'كَراهِيّةِ',
        'كَرِهَ / يَكْرَهُ',
        'لِحاق',
        'مُؤَيِّد',
        'مُتَقَدِّم',
        'مَثّلَ / يُمَثِّلُ',
        'مَدَنِيّة',
        'مَراكِز',
        'مَرْفوض',
        'مُستَضعَف',
        'مُستَعِدٌّ',
        'مُسْتَهْلِك',
        'المُستورِدَةِ',
        'مُعاناة',
        'مُعْتَقَدات',
        'مَفتون',
        'مُقَدّسات',
        'مُهَدّدَة',
        'مَواقِف',
        'نَمَط',
        'نَهضَة',
      ];
      for (var i = 0; i < expected.length; i++) {
        final card = unit.singleWhere((w) => w.id == expected[i]);
        final ref = card.bookReferences.singleWhere(
          (r) =>
              r['source_type'] == 'print_textbook_index_position' &&
              r['book'] == 4 &&
              r['part'] == 2 &&
              r['chapter'] == 9,
        );
        expect(ref['printed_headword'], exact[i]);
        expect(ref['printed_glossary_position'], i + 1);
        expect(ref['index'], 26 + i);
        expect(ref['printed_glossary_page'], 434);
        expect(ref['pdf_glossary_page'], 218);
        final listeningTranscript = i + 1 == 27;
        expect(ref['printed_lesson_page'], listeningTranscript ? 452 : 237);
        expect(ref['pdf_lesson_page'], listeningTranscript ? 236 : 21);
      }
      final refs = unit
          .expand((w) => w.bookReferences)
          .where(
            (r) =>
                r['source_type'] == 'print_textbook_index_position' &&
                r['book'] == 4 &&
                r['part'] == 2 &&
                r['chapter'] == 9,
          );
      expect(
        refs.map((r) => r['printed_glossary_position']),
        unorderedEquals(List.generate(61, (i) => i + 1)),
      );
    },
  );
}
