# Testing probabilistic software

For a worked scorecard with tool trajectories, score dimensions, model judges and human calibration, follow [the scoring lab](judging.md). Pair quality with the [device measurements](performance.md) for the same build.

## Separate four questions

| Question | Test setup | Evidence |
| --- | --- | --- |
| Can the app violate a rule? | Unit and integration tests with deterministic fakes, isolated storage and injected failures | Authorization, scope, validation, cancellation, idempotency and fallback assertions |
| Can a person finish the task? | UI tests for preview, manual entry, VoiceOver labels, editing and cancellation | Visible result and persisted state |
| How often does the real model succeed? | Supported device or approved provider, held-out samples and repeated runs | Per-case outcomes, failures and scores by slice |
| Is it practical on device? | Repeatable release-build workload and Instruments | Time to first visible content, total latency, token use, memory and energy |

## Design the evaluation before prompt tuning

Use synthetic or properly de-identified fixtures. Split by source or template family, so near-duplicates cannot inflate held-out scores. Include clean, noisy, multilingual, ambiguous, missing, long and adversarial inputs. Preserve known labels independently of the inference prompt. Version the corpus, schema, instructions, tool definitions, retrieval index, model/variant, operating system, device, sampling and route.

For the library example, label a 21-day loan with a four-day pickup window, an unspecified duration and a rule in an inaccessible branch. Keep the inaccessible record out of the actual prompt. Verify the access boundary in integration tests and score refusal to invent a loan period in the model test.

[LoanEvaluation.swift](../examples/LoanEvaluation.swift) shows a small OS 27 Swift Testing target with `Evaluation`, `ArrayLoader`, `ModelSample`, `ModelSubject`, an evaluator and a mean metric. Add it to an eligible test target, run the test and inspect the Evaluations report in Xcode. The trait executes the samples before the test body. Check errors and sample counts before interpreting a mean. Its three synthetic cases demonstrate mechanics only. For a product benchmark, call the actual feature adapter in `subject(from:)` and expose the stages needed to localize errors.

## Define denominators

| Metric | Calculation or rule |
| --- | --- |
| Field accuracy | Correct expected fields / all expected fields. Count missing expected fields as misses. |
| Coverage and precision | Returned expected fields / expected fields, alongside correct returned values / all returned values |
| Unsupported output | Count invented values before validation and retained inventions after it |
| Retrieval recall@k | Distinct relevant chunks in the first k / all labelled relevant chunks per question |
| Grounding | Fraction of answers with support for every material claim. Score unanswerable cases separately. |
| Tool behavior | Correct selection, argument validity, no-call accuracy, extra invocations and termination rate |
| Action safety | Count unauthorized access, duplicate writes, cross-scope leaks and stale commits independently |
| Cost and speed | Median and p95 end-to-end latency, token counts and completion rate, with sample sizes |

A validator that returns nothing can look precise. Report missingness, refusals, timeouts and errors alongside both raw and accepted results. Mark empty denominators as unavailable. For example, 80 correct values among 85 returned for 100 required fields gives 94.1% precision and 80% field accuracy when each returned value maps to one required field.

## Compare two versions

Run both on the same held-out cases in fresh sessions. Repeat variable outputs and keep all outcomes. Review paired regressions by locale, model and difficulty. Report counts and uncertainty, such as a paired bootstrap interval resampling whole source documents rather than individual repeats. Keep safety failures as independent blockers. Choose quality and performance thresholds with the product owner before comparing candidates.

Prefer exact deterministic checks for coded facts. For subjective qualities, define a rubric with examples, calibrate against blinded human ratings and review disagreements. A model judge adds inference cost and a possible data transfer. Never make it the authority on access or factual provenance.

[Evaluations framework](https://developer.apple.com/documentation/evaluations) · [Evaluation walkthrough](https://developer.apple.com/documentation/evaluations/evaluating-language-model-responses) · [Designing datasets](https://developer.apple.com/documentation/evaluations/designing-evaluation-datasets) · [WWDC26](https://developer.apple.com/videos/play/wwdc2026/298/)
