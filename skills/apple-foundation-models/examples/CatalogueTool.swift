import Foundation
import FoundationModels

/// Request-local budget shared by every copy of the tool.
actor LookupBudget {
    enum Failure: Error { case exhausted, invalidCode }
    private var remaining = 1
    func consume() throws {
        guard remaining > 0 else { throw Failure.exhausted }
        remaining -= 1
    }
}

@available(iOS 26, macOS 26, visionOS 26, *)
struct ShelfLookup: Tool {
    let name = "lookupShelf"
    let description = "Find a library shelf by the exact catalogue code printed on a book."
    let requestedCode: String
    let budget: LookupBudget
    // The injected service captures scope and checks current access on every call.
    let lookup: @Sendable (String) async throws -> String?

    @Generable
    struct Arguments {
        @Guide(description: "Exact uppercase catalogue code, for example BK123.")
        var code: String
    }

    func call(arguments: Arguments) async throws -> String {
        try Task.checkCancellation()
        try await budget.consume()
        let code = arguments.code
        guard code == requestedCode, code.utf8.count == 5, code.hasPrefix("BK"),
              code.utf8.dropFirst(2).allSatisfy({ (48...57).contains($0) })
        else { throw LookupBudget.Failure.invalidCode }
        let result = try await lookup(code)
        try Task.checkCancellation()
        guard let shelf = result else { return "No matching book." }
        return String(shelf.prefix(48))
    }
}
