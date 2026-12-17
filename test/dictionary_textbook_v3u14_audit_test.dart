import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Verified textbook positions retain stable cards and prior unit links',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final words = decodeAndMergeCorpora(
        (manifest['files'] as List<dynamic>)
            .cast<String>()
            .map((path) => File(path).readAsStringSync())
            .toList(),
      );
      final nextChapter = filterWordsByChapter(words, 3, 15);
      for (final (id, pos, pdf) in const [
        ('l2u11_026', 17, 149),
        ('l3u15_001', 52, 148),
      ]) {
        final word = nextChapter.singleWhere((w) => w.id == id);
        final refs = word.bookReferences.where(
          (ref) =>
              ref['book'] == 3 &&
              ref['chapter'] == 15 &&
              ref['source_type'] == 'print_textbook_index_position',
        );
        expect(refs, hasLength(1));
        expect(refs.single['printed_glossary_position'], pos);
        expect(refs.single['printed_glossary_page'], 385);
        expect(refs.single['pdf_lesson_page'], pdf);
        expect(
          word.bookReferences.where(
            (ref) =>
                ref['source_type'] ==
                'topic_headings_cross_checked_lexemes_unverified',
          ),
          isNotEmpty,
        );
      }
      final covered15 = [
        for (final word in nextChapter)
          for (final ref in word.bookReferences)
            if (ref['book'] == 3 &&
                ref['chapter'] == 15 &&
                ref['source_type'] == 'print_textbook_index_position')
              ref['printed_glossary_position'] as int,
      ];
      expect(covered15, unorderedEquals(List.generate(52, (i) => i + 1)));
      for (final pos in const [15, 21, 37, 44]) {
        final id = 'bayna_textbook_v3u15_${pos.toString().padLeft(3, '0')}';
        final card = nextChapter.singleWhere((w) => w.id == id);
        final ref = card.bookReferences.single;
        expect(ref['printed_glossary_position'], pos);
        expect(ref['pdf_glossary_page'], 201);
        expect(ref['pdf_lesson_page'], isNull);
        expect(card.examples, hasLength(2));
        expect(card.grammar.length, greaterThan(1));
      }
      for (final (id, pos, label) in const [
        ('l2u14_016', 1, 'حُكْمٌ'),
        ('bayna_textbook_v3u15_002', 2, 'حُلْوَةٌ'),
        ('bayna_textbook_v3u15_003', 3, 'حُلِيٌّ'),
        ('bayna_textbook_v3u15_004', 4, 'خَاطِئٌ'),
        ('bayna_textbook_v3u15_005', 5, 'دَاعٍ'),
        ('bayna_textbook_v3u15_006', 6, 'دَافِئَةٌ'),
        ('l1u12_022', 7, 'دَبَّرَ'),
        ('bayna_textbook_v3u15_008', 8, 'دَمَارٌ'),
        ('bayna_textbook_v3u15_009', 9, 'سَاخِطٌ'),
        ('bayna_textbook_v3u15_010', 10, 'سَامِيَةٌ'),
        ('bayna_textbook_v3u15_011', 11, 'سُمُومٌ'),
        ('bayna_textbook_v3u15_012', 12, 'شُؤُونٌ'),
        ('bayna_textbook_v3u15_013', 13, 'شَاذٌّ'),
        ('l2u03_031', 14, 'شَرِيكٌ'),
        ('bayna_textbook_v3u15_016', 16, 'صَبَّحَ'),
        ('bayna_textbook_v3u15_018', 18, 'ضُحًى'),
        ('ind_noun_education_20261025_161', 19, 'ضِدٌّ'),
        ('bayna_textbook_v3u15_020', 20, 'طَاهِيَةٌ'),
        ('bayna_textbook_v3u15_022', 22, 'ظُرُوفٌ'),
        ('bayna_textbook_v3u15_023', 23, 'عَابِسٌ'),
        ('bayna_textbook_v3u15_024', 24, 'عَاطِفَةٌ'),
        ('bayna_textbook_v3u15_025', 25, 'عَشِيَّةٌ'),
        ('bayna_textbook_v3u15_026', 26, 'عَوَاطِفُ'),
        ('ind_noun_technology_20261026_069', 27, 'فِيدْيُو'),
        ('bayna_textbook_v3u15_028', 28, 'قَاذُورَاتٌ'),
        ('ind_adjective_material_20261025_003', 29, 'قَاسٍ'),
        ('l1u14_020', 30, 'قَصَّرَ'),
        ('bayna_textbook_v3u15_031', 31, 'قُيُودٌ'),
        ('bayna_textbook_v3u15_032', 32, 'كَآبَةٌ'),
        ('bayna_textbook_v3u15_033', 33, 'كِيَانٌ'),
        ('bayna_textbook_v3u15_034', 34, 'لَبِثَ'),
        ('ind_adjective_context_20261025_147', 35, 'مَأْلُوفٌ'),
        ('bayna_textbook_v3u15_036', 36, 'مَتَاعِبُ'),
        ('bayna_textbook_v3u15_038', 38, 'مَسَّى'),
        ('bayna_textbook_v3u15_039', 39, 'مُشْرِقٌ'),
        ('bayna_textbook_v3u15_040', 40, 'مُطْلَقَةٌ'),
        ('bayna_textbook_v3u15_041', 41, 'مُغَطًّى'),
        ('bayna_textbook_v3u15_042', 42, 'مُكَشِّرٌ'),
        ('bayna_textbook_v3u15_043', 43, 'مُكْفَهِرٌّ'),
        ('bayna_textbook_v3u15_045', 45, 'مَلِيءٌ'),
        ('l2u02_006', 46, 'نُزْهَةٌ'),
        ('bayna_textbook_v3u15_047', 47, 'نَغَّصَ'),
        ('bayna_textbook_v3u15_048', 48, 'نَوَادٍ'),
        ('l2u12_009', 49, 'هُوِيَّةٌ'),
        ('l1u14_024', 50, 'وَدَّعَ'),
        ('bayna_textbook_v3u15_051', 51, 'وَزِيرٌ'),
      ]) {
        final card = nextChapter.singleWhere((w) => w.id == id);
        expect(card.arabic, label);
        expect(
          card.bookReferences,
          contains(containsPair('printed_glossary_position', pos)),
        );
        expect(card.examples.length, greaterThanOrEqualTo(2));
        if (pos == 24) {
          expect(card.bookReferences.single['pdf_lesson_page'], 227);
        }
        if (pos == 26) {
          expect(card.bookReferences.single['pdf_lesson_page'], 148);
        }
        if (pos == 27) {
          expect(card.meaning, contains('رَقْمِي'));
          expect(card.additionalMeanings, contains(contains('جِهَازٌ')));
        }
        if (pos == 29) {
          expect(card.additionalMeanings, contains(contains('الظُّرُوفِ')));
        }
        if (pos == 30) {
          expect(card.isInChapter(1, 14), isTrue);
          expect(card.additionalMeanings, contains(contains('الِانْتِظَارِ')));
        }
        if (pos == 34) {
          expect(card.grammar, contains(contains('يَلْبَثُ')));
          expect(card.bookReferences.single['printed_glossary_position'], 34);
        }
        if (pos == 40) {
          expect(card.bookReferences.single['pdf_lesson_page'], 148);
          expect(card.grammar, contains(contains('أَطْلَقَ')));
        }
        if (pos == 46) expect(card.isInChapter(2, 2), isTrue);
        if (pos == 49) {
          expect(card.isInChapter(2, 12), isTrue);
          expect(card.isInChapter(3, 3), isTrue);
        }
        if (pos == 50) expect(card.isInChapter(1, 14), isTrue);
        if (pos == 14) expect(card.isInChapter(2, 3), isTrue);
        if (pos == 1) {
          expect(card.isInChapter(2, 14), isTrue);
          expect(card.meaning, contains('الْقَاضِي'));
          expect(card.additionalMeanings, contains(contains('الْقَاعِدَةِ')));
        }
      }
      final chapter = filterWordsByChapter(words, 3, 14);
      final verified = <int, String>{};
      for (final word in chapter) {
        for (final ref in word.bookReferences) {
          if (ref['book'] != 3 ||
              ref['chapter'] != 14 ||
              ref['source_type'] != 'print_textbook_index_position') {
            continue;
          }
          final position = ref['printed_glossary_position'] as int;
          expect(position, inInclusiveRange(1, 76));
          expect(verified, isNot(contains(position)));
          expect(ref['printed_glossary_page'], 385);
          expect(ref['pdf_glossary_page'], 201);
          verified[position] = word.id;
        }
      }
      const firstBatch = <int, String>{
        1: 'bayna_print41_20261207_005',
        2: 'bayna_scan_v1_086',
        3: 'bayna_print42_20261207_011',
        4: 'bayna_scan_v1_123',
        5: 'bayna_scan_v1_412',
        6: 'bayna_scan_v1_414',
        7: 'bayna_scan_v1_475',
        8: 'bayna_scan_v1_482',
        9: 'l2u15_014',
        10: 'ind_noun_health_20261025_075',
        11: 'bayna_print32_20261206_011',
        12: 'bayna_print33_20261206_009',
        14: 'bayna_print36_20261206_015',
        16: 'bayna_textbook_v3u14_016',
        17: 'bayna_textbook_v3u14_017',
        18: 'bayna_textbook_v3u14_018',
        19: 'l4independent_20261025_b_014',
        21: 'bayna_textbook_v3u14_021',
        22: 'l4independent_20261025_b_034',
        23: 'ind_noun_environment_20261026_096',
        24: 'bayna_textbook_v3u14_024',
        25: 'l4u11_021',
        26: 'bayna_textbook_v3u14_026',
        27: 'bayna_textbook_v3u14_027',
        28: 'bayna_textbook_v3u14_028',
        29: 'bayna_textbook_v3u14_029',
        30: 'l2u15_022',
        31: 'editorial_verbs_nature_20261025_071',
        32: 'bayna_textbook_v3u14_032',
        39: 'ind_noun_health_20261025_082',
        40: 'l2u16_030',
        42: 'bayna_textbook_v3u14_042',
        44: 'ind_noun_health_20261025_054',
        45: 'bayna_textbook_v3u14_045',
        46: 'l2u15_017',
        52: 'bayna_textbook_v3u14_052',
        55: 'ind_noun_health_20261025_044',
        56: 'ind_noun_health_20261025_133',
        57: 'bayna_textbook_v3u14_057',
        60: 'editorial_culinary_20261026_175',
        67: 'ind_adjective_context_20261025_149',
        68: 'bayna_textbook_v3u14_068',
        70: 'l2u01_020',
        72: 'bayna_textbook_v3u14_072',
        73: 'l4draft04_004',
        74: 'ind_noun_health_20261025_081',
        54: 'bayna_textbook_v3u14_054',
        63: 'bayna_textbook_v3u14_063',
        64: 'bayna_textbook_v3u14_064',
        65: 'bayna_textbook_v3u14_065',
        53: 'bayna_textbook_v3u14_053',
        62: 'bayna_textbook_v3u14_062',
        66: 'bayna_textbook_v3u14_066',
        15: 'bayna_textbook_v3u14_015',
        35: 'bayna_textbook_v3u14_035',
        36: 'bayna_textbook_v3u14_036',
        51: 'bayna_textbook_v3u14_051',
        47: 'bayna_textbook_v3u14_047',
        49: 'bayna_textbook_v3u14_049',
        50: 'bayna_textbook_v3u14_050',
        59: 'bayna_textbook_v3u14_059',
        33: 'l2u07_024',
        41: 'editorial_daily_food_20261025_006',
        20: 'bayna_textbook_v3u14_020',
        61: 'bayna_textbook_v3u14_061',
        69: 'editorial_daily_food_20261025_005',
        71: 'bayna_textbook_v3u14_071',
        13: 'bayna_print62_20261207_005',
        34: 'editorial_daily_food_20261025_052',
        76: 'l2u09_022',
        75: 'ind_noun_health_20261025_139',
      };
      for (final pair in firstBatch.entries) {
        expect(verified[pair.key], pair.value, reason: 'Position ${pair.key}');
      }
      for (final (id, word) in const [
        ('bayna_textbook_v3u14_020', 'تَذَوَّقَ'),
        ('bayna_textbook_v3u14_061', 'كَائِنٌ'),
        ('editorial_daily_food_20261025_005', 'مُكَوِّنٌ'),
        ('bayna_textbook_v3u14_071', 'مُنَظِّمٌ'),
        ('bayna_textbook_v3u14_018', 'بَوْلٌ'),
        ('bayna_textbook_v3u14_032', 'جِلْدٌ'),
        ('bayna_textbook_v3u14_042', 'دُمُوعٌ'),
        ('bayna_textbook_v3u14_052', 'ظَمَأٌ'),
        ('bayna_textbook_v3u14_016', 'بَدِيعٌ'),
        ('bayna_textbook_v3u14_027', 'ثَدْيٌ'),
        ('bayna_textbook_v3u14_045', 'سَائِغٌ'),
        ('bayna_textbook_v3u14_021', 'تَشَنُّجَاتٌ'),
        ('bayna_textbook_v3u14_057', 'فِيتَامِينَاتٌ'),
        ('bayna_textbook_v3u14_072', 'نُطْفَةٌ'),
        ('ind_noun_health_20261025_139', 'هَضْمٌ'),
        ('bayna_textbook_v3u14_024', 'تَلَاصَقَ'),
        ('bayna_textbook_v3u14_026', 'تَيَبَّسَ'),
        ('bayna_textbook_v3u14_068', 'مَفَاصِلُ'),
        ('bayna_textbook_v3u14_054', 'عُنْصُرٌ'),
        ('bayna_textbook_v3u14_063', 'مُتَدَثِّرٌ'),
        ('bayna_textbook_v3u14_064', 'مَحْمُولٌ'),
        ('bayna_textbook_v3u14_065', 'مِصْدَاقٌ'),
        ('bayna_textbook_v3u14_053', 'عَرَقٌ'),
        ('bayna_textbook_v3u14_062', 'كَامِنٌ'),
        ('bayna_textbook_v3u14_066', 'مُضِرٌّ'),
        ('bayna_textbook_v3u14_015', 'بَادَ'),
        ('bayna_textbook_v3u14_035', 'حَيَوِيَّةٌ'),
        ('bayna_textbook_v3u14_036', 'حَيَّةٌ'),
        ('bayna_textbook_v3u14_051', 'طَعْمٌ'),
        ('bayna_textbook_v3u14_047', 'سِرٌّ'),
        ('bayna_textbook_v3u14_049', 'شَمَّ'),
        ('bayna_textbook_v3u14_050', 'صُلْبَةٌ'),
        ('bayna_textbook_v3u14_059', 'قُرُونٌ'),
        ('bayna_textbook_v3u14_017', 'بُذُورٌ'),
        ('bayna_textbook_v3u14_028', 'ثِمَارٌ'),
        ('bayna_textbook_v3u14_029', 'جِسْمٌ'),
      ]) {
        final card = chapter.singleWhere((w) => w.id == id);
        expect(card.arabic, word);
        expect(card.grammar, isNotEmpty);
        if (id == 'bayna_textbook_v3u14_047') {
          expect(card.examples, anyElement(contains('صَدِيقَتِهَا')));
          expect(card.examples, anyElement(contains('نَجَاحِهِ')));
        }
        if (id == 'bayna_textbook_v3u14_049') {
          expect(card.examples, anyElement(contains('الْعِطْرِ')));
          expect(card.examples, anyElement(contains('الْخُبْزِ')));
        }
        if (id == 'bayna_textbook_v3u14_061') {
          expect(card.examples, anyElement(contains('وَسَطِ الشَّارِعِ')));
          expect(card.examples, anyElement(contains('الْكَائِنَاتِ الْحَيَّةِ')));
          expect(card.examples, anyElement(contains('الْمِجْهَرِ')));
        }
        if (id == 'bayna_textbook_v3u14_062') {
          expect(card.examples, anyElement(contains('تَحْتَ الْأَرْضِ')));
          expect(card.examples, anyElement(contains('مَوْهِبَةٍ')));
          expect(card.examples, anyElement(contains('الْبُذُورِ')));
        }
        if (id == 'bayna_textbook_v3u14_036') {
          expect(card.examples, anyElement(contains('الْمِجْهَرِ')));
          expect(card.examples, anyElement(contains('الْحَدِيقَةِ')));
          expect(card.examples, anyElement(contains('الْحِجَارَةِ')));
        }
        expect(
          card.examples,
          hasLength(
            id == 'bayna_textbook_v3u14_054' ||
                    id == 'bayna_textbook_v3u14_063'
                ? 5
                : id == 'bayna_textbook_v3u14_016' ||
                    id == 'bayna_textbook_v3u14_020' ||
                    id == 'bayna_textbook_v3u14_024' ||
                    id == 'bayna_textbook_v3u14_026' ||
                    id == 'bayna_textbook_v3u14_036' ||
                    id == 'bayna_textbook_v3u14_047' ||
                    id == 'bayna_textbook_v3u14_045' ||
                    id == 'bayna_textbook_v3u14_049' ||
                    id == 'bayna_textbook_v3u14_052' ||
                    id == 'bayna_textbook_v3u14_061'
                ? 4
                : id == 'ind_noun_health_20261025_139' ||
                      id == 'bayna_textbook_v3u14_015' ||
                      id == 'bayna_textbook_v3u14_018' ||
                      id == 'bayna_textbook_v3u14_027' ||
                      id == 'bayna_textbook_v3u14_029' ||
                      id == 'bayna_textbook_v3u14_032' ||
                      id == 'bayna_textbook_v3u14_053' ||
                      id == 'bayna_textbook_v3u14_057' ||
                      id == 'bayna_textbook_v3u14_062' ||
                      id == 'bayna_textbook_v3u14_064' ||
                      id == 'bayna_textbook_v3u14_065' ||
                      id == 'bayna_textbook_v3u14_066' ||
                      id == 'bayna_textbook_v3u14_071' ||
                      id == 'bayna_textbook_v3u14_072'
                ? 3
                : 2,
          ),
        );
        if (id == 'bayna_textbook_v3u14_072') {
          expect(card.examples.first, startsWith('مِنْ نُطْفَةٍ خَلَقَهُ'));
          expect(card.examples, anyElement(contains('عَلَى الْوَرَقَةِ')));
        }
        if (id == 'bayna_textbook_v3u14_071') {
          expect(card.examples.first, startsWith('تَحْتَاجُ الْغُرْفَةُ'));
          expect(card.examples, anyElement(contains('ضَغْطَ الْغَازِ')));
          expect(card.examples, anyElement(contains('بَرْنَامَجَ الْجَلَسَاتِ')));
        }
        if (id == 'bayna_textbook_v3u14_066') {
          expect(card.examples.first, 'التَّدْخِينُ مُضِرٌّ بِصِحَّةِ الْإِنْسَانِ.');
        }
        if (id == 'bayna_textbook_v3u14_065') {
          expect(card.examples.first, 'سَأَلَهُ الْقَاضِي عَنْ مِصْدَاقِ قَوْلِهِ.');
          expect(card.examples.any((example) => example.contains('النَّتِيجَةُ')), isTrue);
          expect(card.examples.any((example) => example.contains('الْوَثَائِقِ')), isTrue);
        }
        if (id == 'bayna_textbook_v3u14_064') {
          expect(card.examples.first, contains('كَتِفِ وَالِدِهِ'));
          expect(card.examples.any((example) => example.contains('حَاسُوبًا')), isTrue);
        }
        if (id == 'bayna_textbook_v3u14_057') {
          expect(card.examples.first, 'تَنَاوَلَ الْمَرِيضُ كَثِيرًا مِنَ الْفِيتَامِينَاتِ.');
        } else if (id == 'bayna_textbook_v3u14_029') {
          expect(card.examples.first, 'حَافِظْ عَلَى نَظَافَةِ جِسْمِكَ.');
        } else if (id == 'bayna_textbook_v3u14_032') {
          expect(card.examples.first, 'يُصْهَرُ بِهِ مَا فِي بُطُونِهِمْ وَالْجُلُودُ');
        } else if (id == 'bayna_textbook_v3u14_053') {
          expect(card.examples.first, 'سَالَ الْعَرَقُ مِنْ جَبِينِ اللَّاعِبِ.');
        } else if (id == 'bayna_textbook_v3u14_063') {
          expect(card.examples, containsAll(<String>[
            'يَا أَيُّهَا الْمُدَّثِّرُ',
            'قُمْ فَأَنْذِرْ',
          ]));
          expect(card.examples.any((example) => example.contains('بِبِطَانِيَّةٍ')), isTrue);
          expect(card.examples.any((example) => example.contains('بِمِعْطَفِهَا')), isTrue);
        } else if (id == 'bayna_textbook_v3u14_052') {
          expect(card.examples[0], contains('فَأَهْلَكَهُ الظَّمَأُ'));
          expect(card.examples[1], 'ذَلِكَ بِأَنَّهُمْ لَا يُصِيبُهُمْ ظَمَأٌ وَلَا نَصَبٌ');
          expect(card.examples[2], contains('مَسِيرَةٍ طَوِيلَةٍ'));
          expect(card.examples[3], 'أَذْهَبَ شُرْبُ الْمَاءِ ظَمَأَهُ.');
        }
      }
      final oxygen = chapter.singleWhere((w) => w.id == 'l2u15_014');
      expect(oxygen.arabic, 'أُكْسِجِينٌ');
      expect(oxygen.isInChapter(2, 15), isTrue);
      final oxygenIndex = oxygen.bookReferences.singleWhere(
        (ref) =>
            ref['printed_glossary_position'] == 9 &&
            ref['book'] == 3 &&
            ref['chapter'] == 14,
      );
      expect(oxygenIndex['printed_headword'], 'أُكْسُجِين');
      expect(oxygenIndex['pdf_lesson_page'], 128);
      expect(oxygenIndex['printed_lesson_page'], 312);
      expect(
        verified.keys.toSet(),
        Set<int>.from(List.generate(76, (i) => i + 1)),
      );
      for (final (position, id, label) in const [
        (37, 'bayna_textbook_v3u14_037', 'خَلَصَ / يَخْلُصُ'),
        (38, 'bayna_textbook_v3u14_038', 'خَلْقٌ'),
        (43, 'bayna_textbook_v3u14_043', 'دُنْيَا'),
        (48, 'editorial_verbs_home_20261025_043', 'سَكَبَ / يَسْكُبُ'),
        (58, 'bayna_textbook_v3u14_058', 'قَرَّ / يَقَرُّ'),
      ]) {
        expect(verified[position], id);
        final card = chapter.singleWhere((w) => w.id == id);
        final ref = card.bookReferences.singleWhere(
          (r) =>
              r['book'] == 3 &&
              r['chapter'] == 14 &&
              r['printed_glossary_position'] == position,
        );
        expect(ref['printed_headword'], label);
        expect(ref['pdf_lesson_page'], isNull);
        expect(card.grammar.length, greaterThan(1));
        if (id == 'bayna_textbook_v3u14_043') {
          expect(card.examples, hasLength(4));
          expect(card.examples.where((example) => example.contains('ثَوَابُ')), hasLength(1));
        } else if (id == 'editorial_verbs_home_20261025_043') {
          expect(card.examples, hasLength(4));
          expect(card.examples.any((example) => example.contains('مَسْكُوبٍ')), isTrue);
          expect(card.examples.any((example) => example.contains('الشَّايِ')), isTrue);
          expect(card.examples.any((example) => example.contains('الْحَلِيبَ')), isTrue);
          expect(card.examples.any((example) => example.contains('الْمَكْسُورِ')), isTrue);
        } else if (id == 'bayna_textbook_v3u14_058') {
          expect(card.examples, hasLength(5));
          expect(card.examples.any((example) => example.contains('بِنَجَاحِ')), isTrue);
          expect(card.examples.any((example) => example.contains('بَعْدَ نُزُولِ الْمَطَرِ')), isTrue);
          expect(card.examples.any((example) => example.contains('كَيْ تَقَرَّ عَيْنُهَا')), isTrue);
        } else {
          expect(card.examples, hasLength(2));
        }
      }
      final originalIngredient = words.singleWhere(
        (w) => w.id == 'editorial_daily_food_20261025_005',
      );
      expect(originalIngredient.meaning, contains('إِعْدَادِ طَعَامٍ'));
      expect(words.where((w) => w.arabic == 'مَكَوِّنٌ'), isEmpty);
      final organized = words.singleWhere(
        (w) => w.id == 'ind_adjective_context_20261025_085',
      );
      expect(organized.arabic, 'مُنَظَّمٌ');
      expect(verified[71], isNot(organized.id));
      final vein = words.singleWhere((w) => w.id == 'l3u09_018');
      expect(vein.arabic, 'عِرْقٌ');
      expect(vein.isInChapter(3, 9), isTrue);
      expect(verified[53], isNot(vein.id));
      for (final (id, sense) in const [
        ('bayna_print62_20261207_005', 'ضَعْفٌ'),
        ('editorial_daily_food_20261025_052', 'الْأُسُّ الْهِيدْرُوجِينِيُّ'),
        ('l2u09_022', 'الْمَاءِ'),
      ]) {
        final entry = chapter.singleWhere((word) => word.id == id);
        expect(entry.additionalMeanings, contains(contains(sense)));
        expect(entry.examples.length, greaterThanOrEqualTo(2));
      }
      expect(
        words.singleWhere((w) => w.id == 'l2u09_022').isInChapter(2, 9),
        isTrue,
      );
      final intestines = chapter.singleWhere(
        (w) => w.id == 'ind_noun_health_20261025_075',
      );
      expect(intestines.arabic, 'أَمْعَاءٌ');
      expect(words.where((w) => w.arabic == 'أَمْعَاءُ'), isEmpty);
      expect(intestines.grammar, contains(contains('سَبْعَةِ أَمْعَاءٍ')));
      final combustion = chapter.singleWhere(
        (w) => w.id == 'bayna_print41_20261207_005',
      );
      expect(combustion.meaning, contains('النَّارِ'));
      expect(combustion.additionalMeanings, contains(contains('تَتَأَكْسَدُ')));
      final ongoing = chapter.singleWhere((w) => w.id == 'l2u16_030');
      expect(ongoing.isInChapter(2, 16), isTrue);
      expect(ongoing.meaning, contains('التَّيَّارُ الْكَهْرَبَائِيُّ'));
      expect(ongoing.additionalMeanings, contains(contains('جَارِيَةٌ')));
      final movement = chapter.singleWhere((w) => w.id == 'l2u07_024');
      expect(
        movement.additionalMeanings,
        contains(contains('جِسْمٍ مِنْ مَكَانٍ')),
      );
      expect(movement.isInChapter(2, 7), isTrue);
      final precise = chapter.singleWhere(
        (w) => w.id == 'editorial_daily_food_20261025_006',
      );
      expect(precise.additionalMeanings, contains(contains('التَّفَاصِيلَ')));
      final dryness = chapter.singleWhere((w) => w.id == 'l2u15_022');
      expect(
        dryness.additionalMeanings,
        contains(startsWith('نَقْصٌ فِي الْمَاءِ')),
      );
      expect(dryness.chapterOrderFor(3, 14), 24);
      expect(dryness.isInChapter(2, 15), isTrue);
      expect(chapter.where((w) => w.id == 'l3u14_005'), hasLength(1));
      expect(
        filterWordsByChapter(words, 4, 11).where((w) => w.id == 'l4u11_021'),
        hasLength(1),
      );
    },
  );
}
