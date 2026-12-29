import Foundation

/// Minimal lexical baseline for a small, synthetic catalogue. The application
/// constructs the scope from its authenticated principal, never from a prompt.
struct CatalogueScope: Equatable, Sendable {
    let collection: String
    let revision: Int
}

struct Passage: Equatable, Sendable {
    let id: String
    let scope: CatalogueScope
    let text: String
}

enum Evidence {
    private static func terms(_ text: String) -> Set<String> {
        Set(text.lowercased().split { !$0.isLetter && !$0.isNumber }.map(String.init))
    }

    static func retrieve(_ query: String, in index: [Passage],
                         scope: CatalogueScope, limit: Int = 3) -> [Passage] {
        let words = terms(query)
        guard !words.isEmpty, limit > 0 else { return [] }
        var ranked: [(hit: Passage, score: Int)] = []
        for hit in index where hit.scope == scope && !hit.id.isEmpty {
            let score = terms(hit.text).intersection(words).count
            if score > 0 { ranked.append((hit, score)) }
        }
        ranked.sort { $0.score == $1.score ? $0.hit.id < $1.hit.id : $0.score > $1.score }
        return ranked.prefix(limit).map(\.hit)
    }

    /// Checks provenance only. A quote can still be irrelevant or misleading.
    static func verify(id: String, quote: String, retrieved: [Passage],
                       current: CatalogueScope) -> Passage? {
        let matches = retrieved.filter { $0.id == id }
        guard matches.count == 1, let hit = matches.first, hit.scope == current,
              !quote.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty,
              hit.text.contains(quote) else { return nil }
        return hit
    }
}
