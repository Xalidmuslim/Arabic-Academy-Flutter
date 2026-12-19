import 'package:bayna_dictionary/core/textbook_topic_titles.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('All 64 numbered units have an Arabic title, independent of card data', () {
    for (var book = 1; book <= 4; book++) {
      final titles = <String>{};
      for (var unit = 1; unit <= 16; unit++) {
        final title = textbookTopicTitle(book, unit);
        expect(title, matches(RegExp(r'[\u0621-\u064A]')), reason: '$book.$unit');
        expect(titles.add(title!), isTrue, reason: '$book.$unit');
      }
    }
    expect(textbookTopicTitle(1, 16), 'الْعُطْلَةُ');
    expect(textbookTopicTitle(2, 14), 'الْأَمْنُ');
    expect(textbookTopicTitle(3, 14), 'الْمَاءُ أَصْلُ الْحَيَاةِ وَسِرُّهَا');
    expect(textbookTopicTitle(4, 16), 'أَنْوَاعُ الطَّاقَةِ');
    expect(textbookTopicTitle(5, 1), isNull);
    expect(textbookTopicTitle(3, 0), isNull);
    expect(textbookTopicTitle(3, 17), isNull);
  });
}
