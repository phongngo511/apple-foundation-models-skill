import FoundationModels

@main
struct ToolChecks {
    @available(macOS 26, *)
    static func run() async throws {
        let tool = ShelfLookup(requestedCode: "BK123", budget: LookupBudget()) { code in
            precondition(code == "BK123")
            return "Q9"
        }
        let first = try await tool.call(arguments: .init(code: "BK123"))
        precondition(first == "Q9")
        do {
            _ = try await tool.call(arguments: .init(code: "BK123"))
            preconditionFailure("Budget was not enforced")
        } catch LookupBudget.Failure.exhausted {}

        let second = ShelfLookup(requestedCode: "BK123", budget: LookupBudget()) { _ in
            preconditionFailure("Different code reached repository")
        }
        do {
            _ = try await second.call(arguments: .init(code: "BK321"))
            preconditionFailure("Mismatched code accepted")
        } catch LookupBudget.Failure.invalidCode {}

        let missing = ShelfLookup(requestedCode: "BK123", budget: LookupBudget()) { _ in nil }
        let output = try await missing.call(arguments: .init(code: "BK123"))
        precondition(output == "No matching book.")
        print("Tool checks passed")
    }

    static func main() async throws {
        guard #available(macOS 26, *) else { fatalError("Requires macOS 26 or later") }
        try await run()
    }
}
