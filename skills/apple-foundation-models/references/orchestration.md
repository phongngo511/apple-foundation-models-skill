# Model routing and orchestration

## Separate the model from its runtime

| Route | Integration | Check before choosing |
| --- | --- | --- |
| Apple on device | `SystemLanguageModel.default` | Device availability, locale, variant, context and task accuracy |
| Apple Private Cloud Compute (PCC) | `PrivateCloudComputeLanguageModel` on supported OS 27 platforms | Approved managed entitlement in the signed build, remote processing policy, region, availability, network and quota |
| Core AI | `CoreAILanguageModel` via Apple's `coreai-models` package | Compatible export, package version, distribution rights, download size and memory |
| MLX | `MLXLanguageModel` via `MLXFoundationModels` in MLX Swift LM | SDK compatibility, model weights, tokenizer, chat template and device footprint |
| Other local or hosted model | A compatible adapter or a separate application service | Credentials, transfer policy, endpoint, feature support, cost and cancellation |

Claude, GPT and Gemini need an actual provider integration. Codex and Claude Code use this skill while developing an app. Installing the skill does not add a provider to the app. Separate app authentication from any developer tooling.

For a custom OS 27 integration, `LanguageModel` describes capabilities and executor configuration. A `LanguageModelExecutor` bridges requests to the runtime and emits generation updates. Verify how it translates instructions, tool definitions and call IDs, schema constraints, streamed deltas, end conditions, cancellation, usage and failures. Test capability reporting against real requests. Gate `.vision`, `.guidedGeneration`, `.toolCalling` and `.reasoning` independently. Never advertise a guarantee the adapter cannot enforce.

## Choose a workflow

1. **Deterministic pipeline.** Parse → retrieve → extract → validate → review. Swift picks stages. Use typed records between independent sessions. Start here when the steps are known.
2. **Baton pass.** A single dynamic session changes modes. Useful when the next phase needs the prior exchange and all routes share the same privacy scope. [Profiles.swift](../examples/Profiles.swift) changes from lookup to synthesis.
3. **Specialist session.** The parent asks one bounded subquestion in a new session. Send only approved fields and require a typed, attributable result. Cap depth, time and total calls across parent and children. Reject recursive delegation and stale results.
4. **On-demand capabilities.** Load only task-relevant tools and trusted instruction modules. Review any optional FoundationModelsUtilities dependency separately. A retrieved document cannot install instructions or grant tool access.

For an on-device-only feature, keep remote routes out of the allowed set even after an availability failure. If cloud use is permitted, intersect authorization, sensitivity, capabilities, quality and cost before routing. PCC availability alone cannot establish entitlement. Verify signing before invoking the model. Handle quota exhaustion, connectivity loss and refusal separately.

When crossing a data boundary, create a fresh session with an explicit minimal handoff. Review prompts, prior tool output, attachments and summaries for disclosure. A profile change alone leaves session state available. Compare candidate routes on the same held-out tasks, with sanitized inputs and separate sessions. Record cost, quality, throughput and unsupported cases.

[Apple PCC](https://developer.apple.com/documentation/foundationmodels/adding-server-side-intelligence-with-private-cloud-compute) · [LanguageModel](https://developer.apple.com/documentation/foundationmodels/languagemodel) · [Core AI bridge](https://developer.apple.com/documentation/foundationmodels/running-a-core-ai-model-in-a-foundation-models-session) · [MLX bridge](https://github.com/ml-explore/mlx-swift-lm/tree/main/Libraries/MLXFoundationModels) · [WWDC26 orchestration](https://developer.apple.com/videos/play/wwdc2026/242/)
