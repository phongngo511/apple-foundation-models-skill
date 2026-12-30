# Debugging with Instruments and optimizing on device

## Capture a reproducible trace

1. Record device, OS, variant, language, app build, request configuration and a synthetic fixture ID. Specify cold launch, first inference or warm follow-up separately. Use a physical supported device for release decisions.
2. In Xcode choose **Product → Profile** and select **Foundation Models**. Record one interaction, then repeat with the same fixture. Correlate the instrument with signposts for retrieval, request start, first visible result, tool service, validation, cancellation and UI completion. Keep signposts free of source text.
3. Follow the **Session** lane to **Request**. Inspect **Instructions** for the active configuration. Compare **Model Loading**, **Model Inference** and **Tool** intervals. One request may contain multiple inference intervals. Review the call graph and the order of profile transitions using redacted app events.
4. Record time to first token and first usable UI separately. Include validation and rendering in end-to-end latency. Compare consumed, cached and generated tokens. For a custom provider, supplement missing counters with the adapter's measurements.

## Walkthrough — the shelf lookup repeats

**Fixture** — In a development target on OS 27, use [Profiles.swift](../examples/Profiles.swift) and [CatalogueTool.swift](../examples/CatalogueTool.swift). For BK123, return ZQ79 from an in-memory service. Use a fresh session for each trial. The expected path has one request, an inference proposing `lookupShelf`, exactly one successful service call, a tool result, then an answer-only inference. Treat this as an expected trace to verify on your hardware.

1. **Establish a control.** Run `shelfSession(for: "BK123")` with the stub. Ask which shelf holds BK123. Count attempts at tool entry and accepted calls at the service independently. Record whether the final answer includes ZQ79. Leave the one-call budget in place throughout.
2. **Create the failing case.** In a temporary test variant, omit the `onToolOutput` state change. A required lookup can be proposed again. The second attempt should be stopped by the shared budget. Inspect the actual outcome even if the model returns a different failure.
3. **Record.** Select the development scheme, choose **Product → Profile → Foundation Models** and click **Record**. The trace can contain prompts, data and outputs. Use only synthetic inputs, restrict access to the trace and stop after one reproduction. Record the control separately.
4. **Find the request.** Drag over the failure interval. In the detail tree expand the session and request. Select the first inference, inspect the instructions, tool definitions and prompt, then compare the returned call, arguments and tool output to the stub. The inspector shows details for the selected item. Use the Info column to locate errors.
5. **Find the first divergence.** The Instructions lane spans the life of a configuration. In the failing case look for the lookup configuration remaining active after the first output. In the control, inspect the next inference for the answer-only instructions. In the WWDC26 interface yellow represents input processing and orange represents generation. A long tool interval points to a different problem than repeated inference.
6. **Distinguish failures.** Missing tool definition on the first inference suggests a registration or active-profile problem. A tool that ran but threw may never trigger the output hook. If the state changed correctly, check options on the request for a conflicting override. If the service ran once but the transcript looks empty, check error handling and the trace before assuming the call never happened.
7. **Fix and replay.** Restore the transition and remove the conflicting option if present. Keep the service budget. Try an unknown book and a thrown service error, then run [ShelfEvaluation.swift](../examples/ShelfEvaluation.swift) to test tool selection independently of the dynamic handoff. Add a separate assertion on the profile's `didReceiveShelfOutput` and the service count. Compare both traces with the original expected path.

For OS 26, use a static tool session or call the known Swift lookup first and pass the verified result to a second, tool-free session. Trace those boundaries with app signposts. Do not expect OS 27 profile events there.

[Recording at 5:02](https://developer.apple.com/videos/play/wwdc2026/243/?time=302) · [Timeline and tree at 6:04](https://developer.apple.com/videos/play/wwdc2026/243/?time=364) · [Compare cold, warm and restored sessions](performance.md)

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
