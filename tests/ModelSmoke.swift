import Foundation
import FoundationModels
import Darwin

/// Opt in on an eligible Mac. This invokes only the on-device system model
/// with synthetic passages and an in-memory tool.
@main
struct ModelSmoke {
    enum Failure: Error { case unavailable, wrongCitation, unexpectedCall, wrongShelf }

    static func main() async {
        do {
            try await run()
        } catch {
            print("Model smoke test failed:", error)
            exit(1)
        }
    }

    private static func run() async throws {
        guard #available(macOS 27, *), SystemLanguageModel.default.isAvailable else {
            throw Failure.unavailable
        }
        let scope = CatalogueScope(collection: "sample", revision: 1)
        let source = Passage(id: "map", scope: scope, text: "The map loan period is 14 days.")
        let hits = Evidence.retrieve("map loan", in: [source], scope: scope)
        guard let draft = try await selectEvidence(question: "How long is the map loan period?",
                                                  language: Locale(identifier: "en_US"), hits: hits),
              verifiedPassage(for: draft, hits: hits, current: scope) == source,
              draft.quote?.contains("14 days") == true else { throw Failure.wrongCitation }
        print("Verified the cited loan period")

        let session = shelfSession(for: "BK123") { code in
            guard code == "BK123" else { throw Failure.unexpectedCall }
            return "ZQ79"
        }
        let response = try await session.respond(to: "Which shelf holds BK123? Give the shelf code.")
        guard session.properties.didReceiveShelfOutput,
              response.content.contains("ZQ79") else { throw Failure.wrongShelf }
        print("Verified the lookup and answer-only phase")
    }
}
