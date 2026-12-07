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
        2: 'bayna_scan_v1_086',
        3: 'bayna_print42_20261207_011',
        5: 'bayna_scan_v1_412',
        6: 'bayna_scan_v1_414',
        7: 'bayna_scan_v1_475',
        8: 'bayna_scan_v1_482',
        11: 'bayna_print32_20261206_011',
        14: 'bayna_print36_20261206_015',
        19: 'l4independent_20261025_b_014',
        23: 'ind_noun_environment_20261026_096',
        25: 'l4u11_021',
        31: 'editorial_verbs_nature_20261025_071',
        39: 'ind_noun_health_20261025_082',
        44: 'ind_noun_health_20261025_054',
        46: 'l2u15_017',
        55: 'ind_noun_health_20261025_044',
        56: 'ind_noun_health_20261025_133',
        73: 'l4draft04_004',
        74: 'ind_noun_health_20261025_081',
      };
      for (final pair in firstBatch.entries) {
        expect(verified[pair.key], pair.value, reason: 'Position ${pair.key}');
      }
      expect(chapter.where((w) => w.id == 'l3u14_005'), hasLength(1));
      expect(
        filterWordsByChapter(words, 4, 11).where((w) => w.id == 'l4u11_021'),
        hasLength(1),
      );
    },
  );
}
