# Apple Foundation Models in 20 topics

Start with the [app workflow](workflow.md) when implementing a feature. Use this map to trace responsibilities, review a design or find an exercise. Each row has a concrete check you can perform in a project.

## Where each API belongs

```mermaid
flowchart TD
    A["Feature owner and authorized scope"] --> S["LanguageModelSession"]
    A --> R["Retrieval and revision checks"]
    R --> P["Prompt with selected evidence"]
    P --> S
    S --> C{"Configuration"}
    C --> F["Static instructions, tools and model"]
    C --> D["DynamicProfile selects a Profile"]
    D --> I["DynamicInstructions and tool set"]
    I --> X["Inference with selected history"]
    F --> X
    X --> M{"Allowed model"}
    M --> L["SystemLanguageModel on device"]
    M --> B["Private Cloud Compute"]
    M --> O["Other provider or local runtime"]
    L --> V{"Output"}
    B --> V
    O --> V
    V -->|Tool call| T["Swift validates and runs a bounded operation"]
    T -->|Tool output| S
    V -->|Response| G["Validate evidence, scope and revision"]
    G --> U["Preview or confirmed action"]
```

The branches are choices. An on-device-only app can remove the remote branches. A Swift service can also call a model outside the session API. An OS 27 profile chooses a configuration for an inference. It does not grant permissions or erase the session's past. A guided response is a candidate Swift value. The feature owner decides whether it is safe and useful.

## From first inference to release

| # | Topic | What to verify |
| --- | --- | --- |
| 01 | [Inference, model and session](platform.md) | Point to where the app selects data, the model performs inference and Swift makes the final decision. |
| 02 | [Platform and availability](platform.md) · [Locale](localization.md) | Check the SDK, deployment target, device, `SystemLanguageModel` variant, capability and language. Exercise each fallback. |
| 03 | [Session, instructions and prompt](sessions.md) | Compare a follow-up in one `LanguageModelSession` with an unrelated document in a fresh session. |
| 04 | [Guided generation](generation.md) · [Extraction](../examples/Extract.swift) | Model missing facts with `@Generable`, constrain properties with `@Guide` and reject an unsupported citation. |
| 05 | [Prompt design and decoding](generation.md) · [Tokens](context.md) | Change one instruction, sampling option or output budget. Count wrong fields, omissions and decoding failures. |
| 06 | [Streaming and Swift concurrency](integration.md) · [Stream](../examples/Stream.swift) | Render snapshots once, cancel a request and reject a late update. |
| 07 | [Tool calling](tools.md) · [Catalogue](../examples/CatalogueTool.swift) | Validate arguments, bound the call count and simulate an empty or throwing service. |
| 08 | [Dynamic instructions](profiles.md) | Identify which trusted blocks and tools are active on the next inference. |
| 09 | [Profiles and request policy](profiles.md) · [Two phases](../examples/Profiles.swift) | Check the active model, option precedence and the switch from required lookup to answer only. |
| 10 | [History, transcript](sessions.md) and [context management](context.md) | Project history, keep call/output pairs coherent, restore a compatible checkpoint and recover from overflow. |
| 11 | [Session lifecycle and modifiers](profiles.md) | Trace activation, prompt, tool events, response and teardown. Check property reset and duplicate callbacks. |
| 12 | [Multiple models](orchestration.md) | Compare on-device, PCC, Core AI, MLX and provider routes. Demonstrate that a local-only failure stays local. |
| 13 | [Orchestration](orchestration.md) | Choose a fixed pipeline, a profile transition or an isolated specialist. Enforce a shared time and call budget. |
| 14 | [Retrieval, tagging, images and specialized models](retrieval.md) · [Evidence](../examples/Evidence.swift) | Measure retrieval separately from answer support. Recheck OCR, source ID, quote and revision. |
| 15 | [App integration and isolation](integration.md) · [Reader](../examples/ReaderWorkflow.swift) | Identify owners of UI, tools, store and durable state. Open two windows or switch accounts during generation. |
| 16 | [Security and privacy](security.md) · [Product reliability](reliability.md) | Try injected instructions, cross-workspace ID collisions, revoked access, refusals and an interrupted write. |
| 17 | [Probabilistic testing](evaluation.md) · [Scoring and judges](judging.md) | Run deterministic, trajectory and calibrated judge checks. Report errors, denominators and quality by slice. |
| 18 | [Instruments walkthrough](diagnostics.md) | Record a repeated lookup, isolate the first incorrect configuration and replay the fix. |
| 19 | [Edge performance and token caching](performance.md) | Compare cold, warm and restored sessions. Check latency, cache use, memory, energy and answer quality. |
| 20 | [Revision and practice](practice.md) · [Delivery](workflow.md) | Reproduce a failure, explain the fix, show test evidence and name the rollback condition. |

Use the [WWDC chapters](wwdc.md) for demonstrations and the [Apple API index](apple-index.md) for declarations and availability. The checks are engineering exercises. Adapt acceptance thresholds to the feature and device population.
