# Prompting, guided generation and decoding

## Start with a testable contract

For a lending policy, ask for the sentence stating the loan duration and the passage ID. A pickup window is a plausible distractor. Give the model a legitimate way to return missing evidence. Validate the actual duration in code or present the verified source for review.

| Control | Use it for | Probe |
| --- | --- | --- |
| Instructions | Stable task definition, treatment of evidence, omissions and conflict behavior | A passage contains a conflicting command |
| Prompt | One question, bounded labelled passages and their IDs | Two plausible numbers refer to different events |
| `@Generable` | Stable Swift structures, enums or nested outputs | Unknown values can be represented |
| `@Guide` | Field meanings and supported constraints such as ranges or counts | The constraint is satisfiable for missing data |
| `DynamicGenerationSchema` | A schema known only at runtime | Duplicate names, cycles, too many choices or unsupported types |
| `GenerationOptions` | Sampling policy and response budget | A long but valid answer fits, including structure |

Use the [extraction example](../examples/Extract.swift) with [Evidence.swift](../examples/Evidence.swift). It encodes sources separately, requests optional fields and checks the cited span against the exact retrieved passages. JSON serialization prevents ambiguous formatting. It cannot prevent instruction injection or prove that a quote answers the question.

## Choose a schema

Keep stable schemas small. Put disambiguating fields before fields that depend on them. Prefer a constrained enum for a closed taxonomy. For measured amounts, collect the original text, unit and evidence, then parse with trusted locale rules. Use optionals or an explicit unknown case when facts may be absent. Validate correlated fields together.

For runtime schemas, build the root and its dependencies, resolve them with `GenerationSchema(root:dependencies:)`, then pass `schema:` and inspect `GeneratedContent` using the expected property types. Keep allowed field names and sizes under app control. Treat schema construction, unsupported guide, parsing and semantic validation failures as distinct outcomes. Check provider support before falling back to a different output contract.

## Tune one control at a time

- Greedy sampling is useful for reducing variation during comparison. It cannot ensure reproducibility across devices, OS updates or model revisions. Check the SDK's `samplingMode` versus older `sampling` spelling.
- For creative tasks, measure temperature or sampling changes against diversity and quality criteria. For extraction, first test a shorter prompt, examples of ambiguity and a smaller schema.
- `maximumResponseTokens` bounds output. A cap below the minimum useful answer can cause an incomplete result. Test long strings, nested collections and unsupported locales. Keep schema inclusion at its default until evaluation supports changing it.
- For streamed typed output, display optional partial fields defensively. A successful final decode is necessary before accepting a candidate. Continue to check provenance and business rules.

[Prompting](https://developer.apple.com/documentation/foundationmodels/prompting-an-on-device-foundation-model) · [Guided generation](https://developer.apple.com/documentation/foundationmodels/generating-swift-data-structures-with-guided-generation) · [Runtime schemas](https://developer.apple.com/documentation/foundationmodels/dynamicgenerationschema)
