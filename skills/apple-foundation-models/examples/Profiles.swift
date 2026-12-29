import FoundationModels

@available(iOS 27, macOS 27, visionOS 27, *)
extension SessionPropertyValues {
    @SessionPropertyEntry var didReceiveShelfOutput = false
}

@available(iOS 27, macOS 27, visionOS 27, *)
struct ShelfDirections: DynamicInstructions {
    let tool: ShelfLookup
    var body: some DynamicInstructions {
        Instructions("Find the shelf for the supplied book code. Use only the catalogue.")
        tool
    }
}

/// One known-valid code per session. Move to synthesis on any returned output,
/// including "No matching book." The transition conveys no authorization.
@available(iOS 27, macOS 27, visionOS 27, *)
struct ShelfProfile: LanguageModelSession.DynamicProfile {
    @SessionProperty(\.didReceiveShelfOutput) var didReceiveShelfOutput
    let tool: ShelfLookup

    var body: some LanguageModelSession.DynamicProfile {
        if didReceiveShelfOutput {
            Profile {
                Instructions("Give the returned shelf or say the book could not be located.")
            }
            .toolCallingMode(.disallowed)
        } else {
            Profile { ShelfDirections(tool: tool) }
                .toolCallingMode(.required)
                .onToolOutput { _, _ in didReceiveShelfOutput = true }
        }
    }
}

@available(iOS 27, macOS 27, visionOS 27, *)
func shelfSession(for code: String,
                  lookup: @escaping @Sendable (String) async throws -> String?) -> LanguageModelSession {
    let tool = ShelfLookup(requestedCode: code, budget: LookupBudget(), lookup: lookup)
    let session = LanguageModelSession(profile: ShelfProfile(tool: tool))
    session.transcriptErrorHandlingPolicy = .revertTranscript
    return session
}
