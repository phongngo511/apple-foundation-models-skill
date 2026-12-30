---
name: apple-foundation-models
description: Implement, review, debug and evaluate Apple Foundation Models features in Swift apps for iOS, macOS and other Apple platforms. Use for on-device inference, LanguageModelSession, prompts, RAG, tool calling, dynamic profiles, guardrails, localization, model judges, Instruments and token caching.
license: MIT
---

# Apple Foundation Models

## Choose the task

- **Build or extend a feature** — Follow the [app workflow](references/workflow.md). Inspect the app first. Define the output, allowed data, route and fallback. Build a complete narrow path, test it with synthetic cases, then measure quality and performance. Deliver the requested code and report the checks.
- **Debug** — Reproduce one failure with sanitized input. Follow the [trace walkthrough](references/diagnostics.md) and isolate the first wrong step. Change one factor and retest.
- **Review** — Follow input and generated data through the [security review](references/security.md). Check implementation against user expectations and deployment targets. Prioritize concrete issues with file locations and a test.
- **Evaluate or optimize** — Freeze a baseline and choose measurable outcomes before tuning. Use [evaluation](references/evaluation.md), [judge calibration](references/judging.md) or the [performance lab](references/performance.md).
- **Learn or explain** — Trace a single request with the [architecture and 20-topic map](references/coverage.md). Use [practice cases](references/practice.md) when exercises help.

## Pick the smallest relevant guide

| Task | Read | Working material |
| --- | --- | --- |
| Pick an API, OS or model, handle device and language availability | [Platform](references/platform.md) · [Localization](references/localization.md) | [Apple API index](references/apple-index.md) |
| Create, reuse, restore or discard a conversation | [Sessions and transcripts](references/sessions.md) | [Cancellation example](examples/Stream.swift) |
| Prompt, constrain output, validate evidence, handle decoding | [Generation](references/generation.md) | [Typed extraction](examples/Extract.swift) |
| Stream previews, integrate SwiftUI, App Intents or persistence | [Isolation and app state](references/integration.md) | [Streaming example](examples/Stream.swift) |
| Design a tool, stop a loop or handle a failed lookup | [Tools](references/tools.md) | [Read-only tool](examples/CatalogueTool.swift) |
| Change instructions, model, options, hooks or properties mid-session | [Dynamic profiles](references/profiles.md) | [Two-phase profile](examples/Profiles.swift) |
| Reduce tokens, project history, recover from overflow | [Context engineering](references/context.md) | [API index](references/apple-index.md) |
| Choose a provider, orchestrate stages or isolate a specialist | [Models and orchestration](references/orchestration.md) | [Profiles](references/profiles.md) |
| Ground an answer, add RAG, scan documents, understand images or classify | [Retrieval and inputs](references/retrieval.md) | [Lexical baseline](examples/Evidence.swift) |
| Protect data, review changes, recover from failures | [Privacy and reliability](references/reliability.md) | [Tools](references/tools.md) |
| Test a probabilistic feature or compare releases | [Evaluation](references/evaluation.md) | [Metrics](examples/LoanEvaluation.swift) · [Judge](examples/JudgeEvaluation.swift) · [Tool path](examples/ShelfEvaluation.swift) |
| Investigate wrong answers, loops, latency or energy | [Debugging and performance](references/diagnostics.md) | [Measurement script](scripts/measure.py) |

Open only the relevant pages. Search the long index by symbol. Use [WWDC chapters](references/wwdc.md) for focused demonstrations. Resolve names and availability against the target SDK and Apple's linked member pages. Distinguish framework behavior, package APIs and application patterns. If the local SDK cannot compile a requested path, say which part remains unverified.

## While working

- Prefer an independent on-device session for unrelated work. Keep the project's existing routing constraints. A change of profile may retain prior context. Require a permitted data path before enabling a remote model, service or tool.
- Keep authorization, arithmetic, persistence and irreversible actions under application control. A generated value is a candidate. Check evidence and current scope before showing it, then apply the product's confirmation and write rules.
- For implementation, test a successful case and the failure that matters most to the feature. Separate deterministic checks from real-model measurements. Record the target, evidence and untested cases. Never imply that compilation measures model quality.
- For a review, prioritize concrete data leaks, overlapping requests, unsupported APIs and unsafe effects. Cite the relevant code and give a reproduction or regression test. For debugging, isolate the failed step before changing prompts.
