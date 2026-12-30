import Foundation
import Observation

/// Keep one instance per reading surface. The host supplies authorized snapshots
/// and must invalidate on sign-out, revocation, document change or workspace switch.
@available(iOS 26, macOS 26, visionOS 26, *)
@MainActor @Observable
final class ReaderWorkflow {
    enum State: Equatable {
        case idle, loading, noEvidence, manual, unavailable, unsupportedLanguage
        case review(Passage)
    }

    private(set) var state = State.idle
    private var request = UUID()

    func invalidate() {
        request = UUID()
        state = .idle
    }

    /// scope() must read trusted, current authorization. Return nil after revocation.
    /// select is injectable for deterministic tests. Its default uses no tools or network.
    func search(_ question: String, language: Locale, index: [Passage],
                scope: () -> CatalogueScope?,
                select: (String, Locale, [Passage]) async throws -> CitationDraft? = selectEvidence) async {
        invalidate()
        let ticket = request
        guard let initial = scope(), !Task.isCancelled else { return }
        // This small, in-memory baseline is for bounded fixtures. Run large index queries
        // off the main actor and recheck identity before forwarding the hits to the model.
        guard question.utf8.count <= 512 else { state = .manual; return }
        let hits = Evidence.retrieve(question, in: index, scope: initial)
        guard !hits.isEmpty else { state = .noEvidence; return }
        state = .loading
        let next: State
        do {
            let draft = try await select(question, language, hits)
            if let draft, let passage = verifiedPassage(for: draft, hits: hits, current: initial) {
                next = .review(passage)
            } else {
                next = .noEvidence
            }
        } catch is CancellationError {
            next = .idle
        } catch LookupFailure.unsupportedLocale {
            next = .unsupportedLanguage
        } catch LookupFailure.unavailable {
            next = .unavailable
        } catch {
            next = .manual
        }

        // Avoid even an error message from a request replaced during the await.
        guard ticket == request else { return }
        guard !Task.isCancelled, scope() == initial else { state = .idle; return }
        state = next
    }
}
