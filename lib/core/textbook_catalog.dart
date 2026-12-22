import 'dictionary_data.dart';

/// Counts transcribed from the second-edition chapter indices (see audit).
/// Keep in sync with TEXTBOOK_INDEX_PAGES in tools/validate_dictionary.py.
const _expectedPositions = <int, List<int>>{
  1: [48, 45, 52, 36, 55, 37, 42, 29, 38, 42, 41, 39, 27, 56, 51, 47],
  2: [69, 60, 71, 57, 60, 65, 53, 50, 68, 58, 61, 53, 48, 60, 52, 61],
  3: [41, 39, 49, 48, 42, 46, 45, 56, 52, 54, 58, 63, 66, 76, 52, 65],
  4: [64, 67, 68, 53, 44, 38, 33, 50, 61, 45, 46, 58, 40, 35, 32, 50],
};

int? expectedTextbookPositions(int book, int chapter) {
  final counts = _expectedPositions[book];
  return counts == null || chapter < 1 || chapter > counts.length
      ? null
      : counts[chapter - 1];
}

/// A lesson-page witness belongs to the course without occupying a glossary slot.
bool isVerifiedTextbookReference(Map<String, dynamic> ref) {
  final book = ref['book'];
  final chapter = ref['chapter'];
  if (book is! int ||
      chapter is! int ||
      expectedTextbookPositions(book, chapter) == null) {
    return false;
  }
  final position = ref['printed_glossary_position'];
  if (ref['source_type'] == 'print_textbook_index_position') {
    return position is int && position > 0;
  }
  final printed = ref['printed_lesson_page'];
  final pdf = ref['pdf_lesson_page'];
  final source = ref['source_url'];
  final index = ref['index'];
  final part = ref['part'];
  return ref['source_type'] == 'print_textbook_lesson_word' &&
      (part == 1 || part == 2) &&
      !ref.containsKey('printed_glossary_position') &&
      !ref.containsKey('printed_glossary_page') &&
      !ref.containsKey('pdf_glossary_page') &&
      index is int &&
      index > 0 &&
      printed is int &&
      printed > 0 &&
      pdf is int &&
      pdf > 0 &&
      source is String &&
      source.endsWith('.pdf#page=$pdf');
}

// Printed positions remain evidence even when the headword is a phrase.
const _nonLexicalGlossaryPositions = <(int, int), Set<int>>{
  (1, 2): {6, 22, 33, 42},
  (1, 3): {8, 36, 37, 39, 52},
  (1, 6): {4, 5, 7, 11, 24, 31, 32},
  (1, 7): {11, 13, 25, 31, 32, 33, 39, 42},
  (1, 8): {4, 19, 20, 21, 22, 24, 25},
};

/// A read-only view over the merged corpus. Card IDs and content are unchanged.
class TextbookCatalog {
  final Map<int, Map<int, List<Word>>> _topics = {};
  final List<Word> extras = [];
  final Map<(int, int), Set<int>> _coveredPositions = {};

  TextbookCatalog(Iterable<Word> words) {
    final positions = <int, Map<int, Map<String, int>>>{};
    for (final word in words) {
      var included = false;
      for (final ref in word.bookReferences.where(
        isVerifiedTextbookReference,
      )) {
        final book = ref['book'] as int;
        final chapter = ref['chapter'] as int;
        final glossaryPosition = ref['printed_glossary_position'] as int?;
        if (glossaryPosition != null) {
          _coveredPositions
              .putIfAbsent((book, chapter), () => {})
              .add(glossaryPosition);
        }
        if (_nonLexicalGlossaryPositions[(book, chapter)]?.contains(
              glossaryPosition,
            ) ??
            false) {
          continue;
        }
        included = true;
        final position =
            glossaryPosition ??
            (expectedTextbookPositions(book, chapter)! + (ref['index'] as int));
        final order = positions
            .putIfAbsent(book, () => {})
            .putIfAbsent(chapter, () => {});
        final previous = order[word.id];
        if (previous == null || position < previous) order[word.id] = position;
        if (previous == null) {
          _topics
              .putIfAbsent(book, () => {})
              .putIfAbsent(chapter, () => [])
              .add(word);
        }
      }
      if (!included) extras.add(word);
    }
    for (final book in _topics.entries) {
      for (final chapter in book.value.entries) {
        final order = positions[book.key]![chapter.key]!;
        chapter.value.sort((a, b) {
          final cmp = order[a.id]!.compareTo(order[b.id]!);
          return cmp != 0 ? cmp : a.id.compareTo(b.id);
        });
      }
    }
  }

  Map<int, List<int>> get chapters => {
    for (final book in _topics.entries)
      book.key: book.value.keys.toList()..sort(),
  };

  int coveredPositions(int book, int chapter) =>
      _coveredPositions[(book, chapter)]?.length ?? 0;

  List<Word> topic(int book, int chapter) =>
      _topics[book]?[chapter] ?? const [];

  List<Word> volume(int book) {
    final seen = <String>{};
    final chapterNumbers = _topics[book]?.keys.toList() ?? <int>[];
    chapterNumbers.sort();
    return [
      for (final chapter in chapterNumbers)
        ...topic(book, chapter).where((word) => seen.add(word.id)),
    ];
  }
}
