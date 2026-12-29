---
name: apple-foundation-models
description: Build, review, debug and evaluate Swift features that use Apple’s FoundationModels framework or Evaluations. Use for LanguageModelSession, guided generation, tool calling, dynamic profiles, local or Private Cloud Compute routing, document retrieval, context limits, Instruments traces and model regressions on Apple platforms.
---

# Apple Foundation Models

Start with the feature's contract. What evidence may the model see, what should it produce, what happens if it cannot run, and which code owns the decision? For an explanation, trace one request through those boundaries. For a change, inspect the project's SDK, minimum OS, isolation defaults, tests and existing data access path first.

## Pick the smallest relevant guide

| Task | Read | Working material |
| --- | --- | --- |
| Pick an API, OS or model, handle device and language availability | [Platform and inference](references/platform.md) | [Apple API index](references/apple-index.md) |
| Create, reuse, restore or discard a conversation | [Sessions and transcripts](references/sessions.md) | [Cancellation example](examples/Stream.swift) |
| Prompt, constrain output, validate evidence, handle decoding | [Generation](references/generation.md) | [Typed extraction](examples/Extract.swift) |
| Stream previews, integrate SwiftUI, App Intents or persistence | [Isolation and app state](references/integration.md) | [Streaming example](examples/Stream.swift) |
| Design a tool, stop a loop or handle a failed lookup | [Tools](references/tools.md) | [Read-only tool](examples/CatalogueTool.swift) |
| Change instructions, model, options, hooks or properties mid-session | [Dynamic profiles](references/profiles.md) | [Two-phase profile](examples/Profiles.swift) |
| Reduce tokens, project history, recover from overflow | [Context engineering](references/context.md) | [API index](references/apple-index.md) |
| Choose a provider, orchestrate stages or isolate a specialist | [Models and orchestration](references/orchestration.md) | [Profiles](references/profiles.md) |
| Ground an answer, add RAG, scan documents, understand images or classify | [Retrieval and inputs](references/retrieval.md) | [Lexical baseline](examples/Evidence.swift) |
| Protect data, review changes, recover from failures | [Privacy and reliability](references/reliability.md) | [Tools](references/tools.md) |
| Test a probabilistic feature or compare releases | [Evaluation](references/evaluation.md) | [Swift evaluation](examples/LoanEvaluation.swift) |
| Investigate wrong answers, loops, latency or energy | [Debugging and performance](references/diagnostics.md) | [Practice cases](references/practice.md) |

Open only the relevant pages. Search the long index by symbol. Resolve names and availability against the target SDK and Apple's linked member pages. Distinguish framework behavior, package APIs and application patterns. If the local SDK cannot compile a requested path, say which part remains unverified.

## While working

- Prefer an independent on-device session for unrelated work. Keep the project's existing routing constraints. A change of profile may retain prior context. Require a permitted data path before enabling a remote model, service or tool.
- Keep authorization, arithmetic, persistence and irreversible actions under application control. A generated value is a candidate. Check evidence and current scope before showing it, then apply the product's confirmation and write rules.
- For implementation, test a successful case and the failure that matters most to the feature. Separate deterministic checks from real-model measurements. Record the target, evidence and untested cases. Never imply that compilation measures model quality.
- For a review, prioritize concrete data leaks, overlapping requests, unsupported APIs and unsafe effects. Cite the relevant code and give a reproduction or regression test. For debugging, isolate the failed step before changing prompts.
