import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index11(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 2 &&
    ref['chapter'] == 11 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 11 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 11);
    final refs = unit.expand((word) => word.bookReferences).where(index11);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(58, (i) => i + 1)));
    expect(unit.length, 88);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_018', 1, 63, 'أَبْيَاتٌ'),
      ('bayna_print09_13_restored_20261119_010', 2, 63, 'أَرْطَبَ'),
      ('l4draft02_030', 3, 62, 'إِسَاءَةٌ'),
      ('bayna_scan_v1_275', 4, 62, 'إِسْكَافِيٌّ'),
      ('editorial_arts_20261026_122', 5, 62, 'إِلْقَاءٌ'),
      ('bayna_print30_20261206_003', 6, 62, 'أَمْثَالٌ'),
      ('bayna_print59_20261207_004', 7, 63, 'اِنْتَهَزَ / يَنْتَهِزُ'),
      (
        'editorial_verbs_nature_20261025_083',
        8,
        null,
        'اِنْكَسَرَ / يَنْكَسِرُ',
      ),
      ('bayna_textbook_v3u11_009', 9, 63, 'ثَأْرٌ'),
      ('l4draft06_008', 10, 62, 'جَزَاءٌ'),
      ('bayna_textbook_v3u11_011', 11, 63, 'جَلَبَ / يَجْلِبُ'),
      ('bayna_textbook_v3u11_012', 12, 62, 'جُنُودٌ'),
      ('bayna_textbook_v3u11_013', 13, 63, 'جَنَى / يَجْنِي'),
      ('bayna_textbook_v3u11_014', 14, 63, 'حَقْنٌ'),
      ('l2u07_014', 15, 63, 'خَبَرٌ'),
      ('bayna_textbook_v3u11_016', 16, 63, 'خَطِيبٌ'),
      ('bayna_textbook_v3u11_017', 17, 62, 'خُلْفٌ'),
      ('bayna_textbook_v3u11_018', 18, 63, 'خَيْبَةٌ'),
      ('bayna_textbook_v3u11_019', 19, 63, 'دِمَاءٌ'),
      ('bayna_textbook_v3u11_020', 20, 63, 'دِيَةٌ'),
      ('bayna_textbook_v3u11_021', 21, 62, 'رَاجِعٌ'),
      ('editorial_verbs_learning_20261025_037', 22, 62, 'رَاقَبَ / يُرَاقِبُ'),
      ('bayna_textbook_v3u11_023', 23, 63, 'رُطَبٌ'),
      ('bayna_textbook_v3u11_024', 24, null, 'رَقَبَةٌ'),
      ('bayna_textbook_v3u11_025', 25, 63, 'زَهَا / يَزْهُو'),
      ('bayna_textbook_v3u11_026', 26, 63, 'زَهْوًا'),
      ('editorial_verbs_social_20261025_071', 27, 62, 'سَاوَمَ / يُسَاوِمُ'),
      ('bayna_textbook_v3u11_028', 28, 62, 'سَطْحٌ'),
      ('bayna_textbook_v3u11_029', 29, 63, 'سَكَتَ / يَسْكُتُ'),
      ('bayna_textbook_v3u11_030', 30, 63, 'سَلْبٌ'),
      ('bayna_textbook_v3u11_031', 31, 63, 'شُؤْمٌ'),
      ('bayna_textbook_v3u11_032', 32, 63, 'شَحِيحٌ'),
      ('editorial_verbs_nature_20261025_010', 33, 62, 'صَعِدَ / يَصْعَدُ'),
      ('l2u03_026', 34, 63, 'صُلْحٌ'),
      ('bayna_textbook_v3u11_035', 35, 63, 'ضَيَّعَ / يُضَيِّعُ'),
      ('bayna_textbook_v3u11_036', 36, 63, 'طَلْعٌ'),
      ('bayna_textbook_v3u11_037', 37, 63, 'ظَلَامٌ'),
      ('bayna_textbook_v3u11_038', 38, 62, 'غَاظَ / يَغِيظُ'),
      ('l3u08_026', 39, 63, 'غَفْلَةٌ'),
      ('bayna_textbook_v3u11_040', 40, null, 'فَشِلَ / يَفْشَلُ'),
      ('bayna_textbook_v3u11_041', 41, 63, 'قَاتِلٌ'),
      ('bayna_textbook_v3u11_042', 42, 62, 'قَاعَاتٌ'),
      ('bayna_textbook_v3u11_043', 43, 64, 'قِيلَ'),
      ('bayna_textbook_v3u11_044', 44, 62, 'مَاهِرٌ'),
      ('l3u10_018', 45, 63, 'مَرْعًى'),
      ('bayna_textbook_v3u11_046', 46, 63, 'مَقْتُولٌ'),
      ('bayna_textbook_v2u09_062', 47, null, 'مَلَكَ / يَمْلِكُ'),
      ('bayna_textbook_v3u11_048', 48, 63, 'مَنْعٌ'),
      ('bayna_textbook_v3u11_049', 49, 63, 'مَوَاعِيدُ'),
      ('bayna_textbook_v3u11_050', 50, 63, 'مِيعَادٌ'),
      ('l1u6_013', 51, 63, 'نَبَّهَ / يُنَبِّهُ'),
      ('bayna_textbook_v3u11_052', 52, 64, 'نَبَحَ / يَنْبَحُ'),
      ('bayna_textbook_v3u11_053', 53, 62, 'نَدِمَ / يَنْدَمُ'),
      ('bayna_textbook_v3u11_054', 54, 62, 'نَمَاذِجُ'),
      ('bayna_textbook_v3u11_055', 55, 63, 'نَهْبٌ'),
      ('bayna_textbook_v3u11_056', 56, 63, 'هَاجَمَ / يُهَاجِمُ'),
      ('bayna_textbook_v3u11_057', 57, 63, 'يَئِسَ / يَيْأَسُ'),
      ('bayna_textbook_v3u11_058', 58, 63, 'يَقِينٌ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index11(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 384);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 184);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index11)).length, 58);
  });
}
