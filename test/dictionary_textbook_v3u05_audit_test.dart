import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index5(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 5 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 5 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 5);
    final refs = unit.expand((word) => word.bookReferences).where(index5);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(42, (i) => i + 1)));
    expect(unit.length, 73);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_019', 1, 115, 'أَبْطَالٌ'),
      ('bayna_scan_v1_116', 2, null, 'أَخْبَرَ / يُخْبِرُ'),
      ('bayna_scan_v1_154', 3, 114, 'إِدْرَاكٌ'),
      ('bayna_scan_v1_332', 4, 115, 'أَشْكَالٌ'),
      ('bayna_scan_v1_426', 5, 115, 'أَعْجَبَ / يُعْجِبُ'),
      ('bayna_print54_20261207_015', 6, 114, 'اِكْتَسَبَ / يَكْتَسِبُ'),
      ('l2u05_017', 7, 115, 'اِنْتِبَاهٌ'),
      ('bayna_print57_20261207_011', 8, 114, 'اِنْتَزَعَ / يَنْتَزِعُ'),
      ('bayna_textbook_v3u05_009', 9, null, 'تَحَوَّلَ / يَتَحَوَّلُ'),
      ('bayna_textbook_v3u05_010', 10, 114, 'تَسْمِيَةٌ'),
      ('bayna_textbook_v3u05_011', 11, 115, 'تَعْلِيقٌ'),
      ('editorial_daily_food_20261025_024', 12, 114, 'تَقْلِيبٌ'),
      ('ind_noun_community_20261026_089', 13, 115, 'تَقْلِيدٌ'),
      ('l3u03_014', 14, 115, 'تَمْيِيزٌ'),
      ('l4independent_20261025_b_028', 15, 115, 'تَنَافَى / يَتَنَافَى'),
      ('bayna_textbook_v3u05_016', 16, null, 'جَذْبٌ'),
      ('bayna_textbook_v3u05_017', 17, 114, 'حَصِيلَةٌ (لُغَوِيَّةٌ)'),
      ('l3u08_024', 18, 115, 'ذَكَاءٌ'),
      ('bayna_textbook_v3u05_019', 19, 114, 'سَالِفِينَ'),
      ('bayna_textbook_v3u05_020', 20, 114, 'سَمَّى / يُسَمِّي'),
      ('bayna_textbook_v3u05_021', 21, 114, 'صَفَحَاتٌ'),
      ('l3u08_028', 22, null, 'ضَحِكَ / يَضْحَكُ'),
      ('bayna_textbook_v3u05_023', 23, 115, 'ظَوَاهِرُ'),
      ('bayna_textbook_v3u05_024', 24, 114, 'عَابِرٌ'),
      ('bayna_textbook_v3u05_025', 25, 115, 'قِيَمٌ'),
      ('bayna_textbook_v3u05_026', 26, 114, 'مُجَالَسَةٌ'),
      ('editorial_textiles_20261025_067', 27, 115, 'مَدَّ / يَمُدُّ'),
      ('bayna_textbook_v3u05_028', 28, 114, 'مُرَبُّونَ'),
      ('l4draft04_033', 29, 115, 'مُرُونَةٌ'),
      ('editorial_textiles_20261025_078', 30, 114, 'مَزَّقَ / يُمَزِّقُ'),
      ('bayna_textbook_v3u05_031', 31, 114, 'مُعَاصِرٌ'),
      ('l2u05_009', 32, 114, 'مَعْرِفَةٌ'),
      ('bayna_textbook_v3u05_033', 33, 115, 'مُغَامِرٌ'),
      ('bayna_textbook_v3u05_034', 34, 114, 'مَفَاتِيحُ'),
      ('ind_noun_education_20261025_046', 35, null, 'مَفَاهِيمُ'),
      ('bayna_textbook_v3u05_036', 36, null, 'مُلَاءَمَةٌ'),
      ('ind_adjective_material_20261025_040', 37, null, 'مُلَوَّنٌ'),
      ('l4draft06_004', 38, 114, 'نَصٌّ'),
      ('semantic_polysemy_20261025_025', 39, 114, 'نَظَرٌ'),
      ('bayna_textbook_v3u05_040', 40, 115, 'هَزْلِيَّةٌ'),
      ('ind_adjective_cognition_20261025_001', 41, 115, 'وَاضِحٌ'),
      ('bayna_textbook_v3u05_042', 42, 115, 'وَاقِعِيَّةٌ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index5(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 174);
      expect(ref['pdf_glossary_page'], 201);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf - 26);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index5)).length, 42);
  });
}
