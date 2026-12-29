# Debugging with Instruments and optimizing on device

## Capture a reproducible trace

1. Record device, OS, variant, language, app build, request configuration and a synthetic fixture ID. Specify cold launch, first inference or warm follow-up separately. Use a physical supported device for release decisions.
2. In Xcode choose **Product → Profile** and select **Foundation Models**. Record one interaction, then repeat with the same fixture. Correlate the instrument with signposts for retrieval, request start, first visible result, tool service, validation, cancellation and UI completion. Keep signposts free of source text.
3. Follow the **Session** lane to **Request**. Inspect **Instructions** for the active configuration. Compare **Model Loading**, **Model Inference** and **Tool** intervals. One request may contain multiple inference intervals. Review the call graph and the order of profile transitions using redacted app events.
4. Record time to first token and first usable UI separately. Include validation and rendering in end-to-end latency. Compare consumed, cached and generated tokens. For a custom provider, supplement missing counters with the adapter's measurements.

## Triage by symptom

| Symptom | First check | Experiment |
| --- | --- | --- |
| Book lookup never fires | Active profile, tool descriptions, capability and call-site mode | Send the same synthetic code to the tool directly, then run with only that tool |
| Repeated lookup | Required mode still active, missing output transition, nested overrides | Record call → output → phase → next configuration. Throw when the budget is exhausted. |
| Correct source, wrong number | Retrieval set, OCR and nearby distractors | Freeze the passages, change one schema field and rescore |
| Old answer appears after navigation | Session owner and request generation | Delay A until B finishes and verify stale callbacks are ignored |
| First result slow only once | Model loading, cold input processing and prefix cache | Compare unprepared and prewarmed sessions using identical prompts |
| Later turns slow down | History growth, repeated tools, unstable prefix or memory pressure | Compare token curves before and after compaction |
| Good model timing, sluggish UI | OCR, synchronous storage, excessive renders or main-actor work | Add Time Profiler and measure the hottest stage independently |

## Change one variable

A shorter input mainly helps prompt processing. Fewer generated tokens can reduce decoding time. Streaming changes perceived latency and may increase render work. Prewarming shifts work earlier and can waste energy when the user abandons the feature. Prefer a stable prefix where it preserves correctness. Do not sacrifice privacy or evidence to reuse cached tokens.

Replay the same mix on the slowest supported device. Compare cold and warm median and p95 latency, time to cancel, peak memory, thermal state and energy across repeated runs. Inspect Allocations for retained sessions, decoded images and indexes. Track quality and omitted fields in the same experiment. For long workloads test a warm device and background transitions. Label small-sample measurements explicitly.

[Foundation Models instrument](https://developer.apple.com/documentation/foundationmodels/analyzing-the-runtime-performance-of-your-foundation-models-app) · [WWDC26 profiling](https://developer.apple.com/videos/play/wwdc2026/243/) · [Cache optimization](https://developer.apple.com/documentation/foundationmodels/optimizing-key-value-caching-in-language-model-sessions)
