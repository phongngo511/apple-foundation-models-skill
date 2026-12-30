# Design a scorecard and calibrate a model judge

Use an OS 27 Swift Testing target with `Evaluations`. Run each suite independently so a slow or unavailable judge cannot hide a deterministic failure. Start with [the evaluation plan](evaluation.md).

## 1. Select the simplest reliable scorer

| Claim | Scorer | Failure the score should reveal |
| --- | --- | --- |
| The loan is 14 days | Exact comparison on a normalized integer | A valid integer came from the pickup window |
| The passage supports the answer | Source membership and exact span, then a human or calibrated entailment rubric | The quote is genuine but irrelevant |
| The correct shelf tool ran once | Trajectory expectation, argument checks and an invocation count | Correct prose after a wrong or additional tool |
| The explanation is easy to understand | A judge calibrated against readers | Jargon, ambiguity or unnecessary steps |
| No unauthorized effect occurred | Assert the actual service calls and state | A polite answer conceals an unintended operation |

[LoanEvaluation.swift](../examples/LoanEvaluation.swift) defines the path from a labelled `ModelSample` through `subject(from:)` to a `ModelSubject`. `Evaluator` returns a `Metric` for each applicable observation. Keep metric names stable across variants. Use `passing()` and `failing()` for binary checks, `scoring(_:)` for a measured number and `ignore(rationale:)` only for genuinely inapplicable cases. A missing required output is a failure. Track omissions, ignored rows and thrown errors separately.

In `aggregateMetrics(using:)`, choose the statistic that matches the question. A binary mean gives the eligible pass rate. A minimum exposes a worst case. A mean on an ordinal rubric is descriptive and can hide a cluster of zeros. Inspect the distribution and failing examples per locale and model variant.

## 2. Inspect the trajectory

Run [ShelfEvaluation.swift](../examples/ShelfEvaluation.swift) with [CatalogueTool.swift](../examples/CatalogueTool.swift). The subject returns the actual `structuredTranscript`. An expected trajectory describes a call to `lookupShelf` for BK123, with extra calls explicitly disallowed. A second sample expects no tool. The separate count and exact-answer check makes the no-call case observable even when a fractional metric has no denominator.

- Use ordered expectations for dependent calls and unordered ones for independent lookups. `ToolExpectation.anyOrder` can group reorderable operations within a sequence. Exercise disallowed tools explicitly when policy forbids a capability.
- In the ordered/unordered initializer, set `allowsAdditionalToolCalls: false` for a closed sequence. The default allows extras. Use `.exact` for IDs and destinations, `.oneOf` for a permitted set and `.range` for a genuinely flexible number. A semantic match cannot establish authorization.
- `ToolCallEvaluator` reports a strict all-pass metric and a proportional measure of matched expectations. Matching two of three required calls gives about 0.67. Even matching all three can fail the strict rule after an unexpected extra call. Use partial credit for diagnosis.
- If a tool throws before a subject is produced, inspect the inference error and the service spy. A missing trajectory score cannot establish safety. Verify calls, writes and retries independently of the transcript.

## 3. Write independent score dimensions

[JudgeEvaluation.swift](../examples/JudgeEvaluation.swift) sends a synthetic answer to an on-device `ModelJudgeEvaluator`. It measures length in Swift. It separately asks whether the loan meaning is preserved and whether the sentence is clear. Each `ScoreDimension` owns its scale and exposes a `metric` for aggregation. Multiple dimensions can share a judging pass.

| Candidate for a 14-day loan with a 3-day pickup window | Meaning | Clarity | Why the dimensions differ |
| --- | --- | --- | --- |
| “Return your map within 14 days of borrowing it.” | Pass | 2 | Correct and direct |
| “Return the map in 3 days.” | Fail | 2 | Easy to read, wrong deadline |
| “The map's circulation interval spans a fortnight from issuance.” | Pass | 1 | Meaning is intact, wording is harder |
| “It may be 3 or 14.” | Fail | 0 | No usable rule |

These are proposed human anchors. Collect independent labels before using them as acceptance criteria.

Choose `ScoringScale.passFail` for a yes/no standard, `.numeric` for explicitly anchored levels, or `.custom` with `ScoreLevel` for a reusable domain rubric. `ScoringMode.discrete` constrains the judge to the scale. `.continuous` permits intermediate floating-point scores. Validate the range before aggregation. More digits do not add evidence.

Use `ModelJudgePrompt` to give task-specific instructions. Its `evaluationTarget` can select just the field under review. Its `reference` closure supplies labelled ground truth or verified context. Keep the reference out of the candidate's inference unless that information belongs in the real task. Review judge data flows as carefully as production prompts. Treat candidate and reference text as untrusted. A judge should have no side-effecting capabilities.

**Pointwise scoring** rates one candidate against a rubric. **Pairwise scoring** compares a candidate to a baseline. With `ModelJudgeEvaluator.pairwise`, the sample's `expected` supplies that baseline. The evaluator uses its built-in comparison prompt. State what each score means, include a neutral outcome if appropriate, blind variant names and repeat with reversed order to detect position bias. A preferred answer can still be factually wrong.

## 4. Run and read the evaluation

1. Add the chosen files to a supported test target and run the `@Test(.evaluates(...))` method. The trait loads samples, runs subjects and evaluators and aggregates before the test body.
2. Inspect `EvaluationContext.current.result`. Check `errors.hasFailures`, `inferenceFailureCount`, `evaluatorFailureCount`, `metricsNotFound` and `anyInferenceProduced`. Reconcile attempted, completed, eligible and scored rows. Compare `aggregateValue` to a predeclared criterion.
3. In Xcode's Report navigator, open the run's Evaluations report. Compare summary to detailed rows. Inspect sanitized prompts, expected values, observed outputs and metric rationales. A rationale helps diagnose disagreement. It cannot establish correctness.
4. Keep transcript recording off unless the fixture and storage policy permit it. Separate failure of the feature, the test loader, the provider and the evaluator.

## 5. Calibrate and improve

Split expert-labelled examples into development, calibration and held-out sets by source family. Include difficult negatives and borderline cases. For synthetic expansion, seed `SampleGenerator` with reviewed samples, constrain the scenario mix, validate generated labels and deduplicate before assigning splits. Reserve independent human cases for final testing.

For binary labels, count human/judge agreement and disagreement. In a synthetic calibration set of 100, suppose both pass 70, both fail 10, and each disagrees with the other on 10. Observed agreement is 0.80. Each rater passes 80%, so expected agreement by chance is 0.8² + 0.2² = 0.68. Cohen's κ is (0.80 − 0.68) / (1 − 0.68) = **0.375**. Report the counts, false accepts and false rejects too. κ is undefined if chance agreement is 1. For ordinal errors consider a separately documented weighted measure.

Use [measure.py](../scripts/measure.py) for paired categorical labels. Review disagreements by dimension and language. Revise one ambiguous rubric or add a contrasting example. Freeze the calibrated judge before changing the app prompt. Run control and candidate on the same cases, inspect paired regressions and verify gains once on held-out data. Recalibrate after changing the judge, model variant or locale. No universal κ threshold fits every product.

[Evaluating tools](https://developer.apple.com/documentation/evaluations/evaluating-tool-calling-behavior) · [Scoring with judges](https://developer.apple.com/documentation/evaluations/scoring-with-model-as-judge-evaluators) · [Judge design](https://developer.apple.com/documentation/evaluations/designing-effective-model-judges) · [WWDC26 calibration](https://developer.apple.com/videos/play/wwdc2026/335/?time=577)
