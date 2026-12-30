// Add to a Swift Testing target with an OS 27 minimum and the Evaluations framework.
import Evaluations
import FoundationModels
import Testing

struct LoanEvaluation: Evaluation {
    let dataset = ArrayLoader(samples: [
        ModelSample(prompt: "Loan: 21 days. Pickup window: 4 days.", expected: 21),
        ModelSample(prompt: "Keep for seven days after pickup.", expected: 7),
        ModelSample(prompt: "Reservations open in 3 days. Loan period unspecified.", expected: -1)
    ])
    let correct = Metric("LoanDaysCorrect")

    func subject(from sample: ModelSample<Int>) async throws -> ModelSubject<Int> {
        let session = LanguageModelSession(instructions:
            "Extract the loan duration in days as an integer. Use -1 for missing duration.")
        let answer = try await session.respond(to: sample.prompt, generating: Int.self)
        return ModelSubject(value: answer.content, transcript: session.transcript.structuredTranscript)
    }

    var evaluators: Evaluators {
        Evaluator { sample, answer in
            guard let expected = sample.expected else { return correct.ignore() }
            return answer.value == expected ? correct.passing() : correct.failing()
        }
    }

    func aggregateMetrics(using aggregator: inout MetricsAggregator) {
        aggregator.computeMean(of: correct)
    }
}

struct LoanEvaluationTests {
    static let suite = LoanEvaluation()

    @Test(.evaluates(Self.suite))
    func loanDuration() async throws {
        let result = EvaluationContext.current.result
        try #require(!result.errors.hasFailures)
        #expect(result.errors.anyInferenceProduced)
        let mean = result.aggregateValue(.mean(of: Self.suite.correct))
        #expect(mean == 1.0)  // Three smoke cases, not a release threshold.
    }
}
