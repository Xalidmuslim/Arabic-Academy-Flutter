import 'dart:convert';

import 'dictionary_data.dart';

/// Editorial additions are stored separately from the original corpus.
/// An entry is shown only when its normalized headword is unambiguous.
class ReviewedFact {
  const ReviewedFact({
    required this.arabic,
    this.i3rab = const [],
    this.i3rabComplete = false,
  });

  final String arabic;
  final List<String> i3rab;
  /// True only when the stored audit covers the whole example.
  final bool i3rabComplete;

  factory ReviewedFact.fromJson(Map<String, dynamic> json) {
    final arabic = (json['ar'] as String? ?? '').trim();
    if (json.containsKey('ru') ||
        arabic.isEmpty ||
        !RegExp(r'[\u0621-\u064A]').hasMatch(arabic) ||
        RegExp(r'[\u0400-\u04FF]').hasMatch(arabic)) {
      throw const FormatException(
          'Reviewed facts must contain Arabic only, without Russian fields');
    }
    final rawAnalysis = json['i3rab_ar'];
    if (rawAnalysis == null) return ReviewedFact(arabic: arabic);
    if (rawAnalysis is! List) {
      throw const FormatException('Example analysis must be a list');
    }
    final analysis = <String>[];
    for (final line in rawAnalysis) {
      if (line is! String ||
          !RegExp(r'[\u0621-\u064A]').hasMatch(line) ||
          RegExp(r'[\u0400-\u04FF]').hasMatch(line)) {
        throw const FormatException('Example analysis must contain Arabic only');
      }
      analysis.add(line.trim());
    }
    return ReviewedFact(
      arabic: arabic,
      i3rab: List<String>.unmodifiable(analysis),
      i3rabComplete: analysis.isNotEmpty && json['i3rab_complete'] == true,
    );
  }
}

class ReviewedArticle {
  const ReviewedArticle({
    required this.arabic,
    required this.definition,
    required this.grammar,
    required this.synonyms,
    required this.contrasts,
    required this.examples,
    required this.important,
    required this.sourceUrls,
    this.sourcePdfPage,
    this.sourcePrintedPage,
    this.sourceAttributionDisputed = false,
    this.sourceLabels = const {},
  });

  final String arabic;
  final List<ReviewedFact> definition;
  final List<ReviewedFact> grammar;
  final List<ReviewedFact> synonyms;
  final List<ReviewedFact> contrasts;
  final List<ReviewedFact> examples;
  final List<ReviewedFact> important;
  final List<String> sourceUrls;
  final int? sourcePdfPage, sourcePrintedPage;
  final bool sourceAttributionDisputed;
  final Map<String, String> sourceLabels;

  factory ReviewedArticle.fromJson(Map<String, dynamic> json) {
    List<ReviewedFact> facts(String field) =>
        (json[field] as List<dynamic>? ?? const [])
            .map((value) => ReviewedFact.fromJson(
                Map<String, dynamic>.from(value as Map)))
            .toList(growable: false);

    final arabic = (json['arabic'] as String? ?? '').trim();
    final sources = (json['source_urls'] as List<dynamic>? ?? const [])
        .cast<String>();
    if (json.containsKey('translation_ru') || arabic.isEmpty ||
        sources.isEmpty || sources.any((s) => !s.startsWith('https://'))) {
      throw const FormatException('Reviewed article requires Arabic headword and HTTPS sources');
    }
    final definition = facts('definition');
    final grammar = facts('grammar');
    final examples = facts('examples');
    final important = facts('important');
    if (definition.isEmpty || grammar.isEmpty || examples.isEmpty ||
        important.isEmpty) {
      throw const FormatException('Reviewed article is missing essential explanations');
    }
    final visual = json['visual_verification'];
    final disputed =
        json['source_review'] == 'source_headword_mismatch_requires_relocation' ||
        (visual is Map &&
            visual['status'] == 'source_headword_mismatch_requires_relocation');
    final labels = <String, String>{};
    final rawLabels = json['source_labels'];
    if (rawLabels is Map) {
      for (final url in sources) {
        final label = rawLabels[url];
        if (label is String && label.trim().isNotEmpty) {
          labels[url] = label.trim();
        }
      }
    }
    int? page(String key) {
      final value = json[key];
      return !disputed && value is int && value > 0 ? value : null;
    }
    return ReviewedArticle(
      arabic: arabic,
      definition: definition,
      grammar: grammar,
      synonyms: facts('synonyms'),
      contrasts: facts('contrasts'),
      examples: examples,
      important: important,
      sourceUrls: sources,
      sourcePdfPage: page('source_pdf_page'),
      sourcePrintedPage: page('source_printed_page'),
      sourceAttributionDisputed: disputed,
      sourceLabels: Map<String, String>.unmodifiable(labels),
    );
  }
}

/// Normalize only the order of combining marks in a fully vocalized word.
/// Do NOT strip harakat or fold hamza/alef: those operations erase important
/// lexical distinctions, e.g. أَبْطَالٌ versus إِبْطَالٌ.
///
/// This canonical mark key is for equality checks, not for display.
String canonicalVocalizedHeadword(String input) {
  return input.replaceAllMapped(
    RegExp(r'[\u064B-\u065F\u0670]+'),
    (match) {
      final marks = match.group(0)!.runes.toList()..sort();
      return String.fromCharCodes(marks);
    },
  );
}

/// Reject duplicate fully vocalized headwords, including equivalent mark
/// orderings, while allowing genuinely distinct vowel patterns and hamzas.
Map<String, ReviewedArticle> decodeReviewedArticles(String jsonText) {
  final root = jsonDecode(jsonText) as Map<String, dynamic>;
  if (root['schema_version'] != 2) {
    throw const FormatException('Unsupported reviewed lexicon schema');
  }
  final articles = <String, ReviewedArticle>{};
  for (final value in root['entries'] as List<dynamic>) {
    final article = ReviewedArticle.fromJson(
        Map<String, dynamic>.from(value as Map));
    final key = canonicalVocalizedHeadword(article.arabic);
    if (articles.containsKey(key)) {
      throw FormatException('Ambiguous reviewed headword: ${article.arabic}');
    }
    articles[key] = article;
  }
  return articles;
}

/// Match fully vocalized articles by existing stable IDs. Homographs with
/// different vowels are distinct; ambiguous duplicate mark order is excluded.
Map<String, ReviewedArticle> matchReviewedArticles(
    Iterable<Word> words, Map<String, ReviewedArticle> reviewed) {
  final corpus = words.toList(growable: false);
  final counts = <String, int>{};
  final exactCounts = <String, int>{};
  for (final word in corpus) {
    final key = canonicalVocalizedHeadword(word.arabic);
    counts[key] = (counts[key] ?? 0) + 1;
    exactCounts[word.arabic] = (exactCounts[word.arabic] ?? 0) + 1;
  }
  return {
    for (final word in corpus)
      if (reviewed.containsKey(canonicalVocalizedHeadword(word.arabic)) &&
          (counts[canonicalVocalizedHeadword(word.arabic)] == 1 ||
              (reviewed[canonicalVocalizedHeadword(word.arabic)]!.arabic ==
                      word.arabic &&
                  exactCounts[word.arabic] == 1)))
        word.id: reviewed[canonicalVocalizedHeadword(word.arabic)]!,
  };
}
