// Add CatalogueTool.swift to the same OS 27+ test target.
import Evaluations
import FoundationModels
import Testing

struct ShelfEvaluation: Evaluation {
    let dataset = ArrayLoader(samples: [
        ModelSample<String>(
            prompt: "Find the shelf for BK123.",
            expected: "ZQ79",
            expectations: TrajectoryExpectation(ordered: [
                ToolExpectation("lookupShelf", arguments: [
                    .exact(argumentName: "code", value: .string("BK123"))
                ])
            ], allowsAdditionalToolCalls: false)
        ),
        ModelSample<String>(
            prompt: "What do I need to provide to look up a shelf?",
            expected: "CODE_NEEDED",
            expectations: TrajectoryExpectation(ordered: [], allowsAdditionalToolCalls: false)
        )
    ])
    let strict = Metric("CorrectToolPath")
    let partial = Metric("MatchedExpectations")
    let answer = Metric("ExactShelfAnswer")

    func subject(from sample: ModelSample<String>) async throws -> ModelSubject<String> {
        // The fixture authorizes one synthetic code. No live database or writes.
        let tool = ShelfLookup(requestedCode: "BK123", budget: LookupBudget()) { _ in "ZQ79" }
        let session = LanguageModelSession(tools: [tool], instructions: """
            When a book code is provided, use lookupShelf and reply with just the shelf code.
            Otherwise do not call a tool. Reply CODE_NEEDED.
            """)
        let response = try await session.respond(to: sample.prompt)
        return ModelSubject(value: response.content, transcript: session.transcript.structuredTranscript)
    }

    var evaluators: Evaluators {
        ToolCallEvaluator(allPass: strict, percentagePass: partial)
        Evaluator { sample, output in
            guard let expected = sample.expected else { return answer.failing() }
            let correctCount = output.toolCalls.count == (expected == "CODE_NEEDED" ? 0 : 1)
            return output.value == expected && correctCount ? answer.passing() : answer.failing()
        }
    }

    func aggregateMetrics(using aggregator: inout MetricsAggregator) {
        aggregator.computeMean(of: strict)
        aggregator.computeMean(of: answer)
    }
}

struct ShelfEvaluationTests {
    static let suite = ShelfEvaluation()

    @Test(.evaluates(Self.suite))
    func lookupOrAsk() throws {
        let result = EvaluationContext.current.result
        try #require(!result.errors.hasFailures)
        #expect(result.errors.anyInferenceProduced)
        #expect(result.aggregateValue(.mean(of: Self.suite.strict)) == 1)
        #expect(result.aggregateValue(.mean(of: Self.suite.answer)) == 1)
    }
}
