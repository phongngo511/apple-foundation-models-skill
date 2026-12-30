# Edge performance lab

**Question** — Does keeping a stable prefix make the next answer appear sooner without losing evidence? Start with a small local task that needs one inference. Use [Instruments](diagnostics.md) to identify where time goes before tuning. Then repeat the experiment with your actual feature, including tools and UI.

## 1. Separate the costs

| Interval | Measure | First experiment |
| --- | --- | --- |
| User action → request | Retrieval, OCR, database work, image conversion | Prefilter pages, prepare bounded value snapshots off the main actor |
| Request → first model token | Loading, input processing, scheduling, time to first token (TTFT) | Compare prewarming, input length and prefix reuse separately |
| First token → first useful preview | Stream buffering, partial fields and view rendering | Put a useful short field first, coalesce view updates |
| Model generation | Total output tokens divided by the generation interval | Shorten output or use a compact enum, then check truncation and omissions |
| Tool call → next inference | Call count, waiting time, returned tokens | Bound results and stop repeated calls after the first valid return |
| Final output → usable result | Verification, formatting, display and persistence | Profile the app, check cancellation and move expensive transforms off the main actor |

Use a monotonic clock for app intervals. The first streamed snapshot may contain several tokens. Label it time to first snapshot if you cannot observe TTFT. A tool call can start before any visible answer. Do not add overlapping durations to estimate wall time. Record end-to-end latency separately.

## 2. Understand what the cache saves

A key-value (KV) cache holds intermediate attention state for an already processed token prefix. If two requests share their first 800 tokens and diverge at token 801, the model may reuse work for that prefix. Identical text later in the prompt need not be reusable. Cache lifetime and support depend on the runtime. Reuse reduces input work and leaves those tokens in the [context budget](context.md).

- Keep stable instructions first. Group changing details such as the question and date near the end. Avoid fresh timestamps or randomized ordering at the beginning. Keep an authorized tool set stable when possible. Remove a revoked tool immediately even if it invalidates the prefix.
- Changing a profile, tool schema or early history entry can change many downstream tokens. Compare a growing, append-only history with a periodic compact checkpoint. Rewriting history on every turn can cost more than it saves.
- When a user opens a feature they are likely to use, try `session.prewarm(promptPrefix:)` with the exact known start of the upcoming prompt. Submit the full prompt on the same session. Measure the preparation interval and abandoned preparations as well as the latency after tapping Send.
- Restoring a transcript reconstructs conversation data. It does not serialize the KV cache. Never keep a session across users to improve hit rates. Treat cached app answers, retrieval indexes and derived summaries as separately scoped data with invalidation rules.

## 3. Run a controlled comparison

Use a fixed OS build, model variant, locale, data revision, generation settings and supported device. Start a fresh isolated run for each variant. Keep a second set of representative long and multilingual cases. Record the input and output lengths so a shorter answer cannot masquerade as faster decoding.

1. **Cold** — Create a fresh session without prewarming. Record the first request. Check the Model Loading lane separately. A fresh session alone cannot prove the model was unloaded.
2. **Warm** — In that session, ask a fixed follow-up. Save the authorized transcript immediately before this follow-up for the next comparison. Keep a consistent number of prior turns.
3. **Restored** — Recreate the session from that saved state with matching model, tools, instructions and permissions. Submit the same follow-up. Compare against warm. Inspect both input lengths and cached counts.
4. **Intervention** — Repeat with just one change. For example, move a changing date from the first instruction to the last part of the prompt. Compare each phase against its own control. Test prewarming in a separate variant.
5. **Countercheck** — Alternate control and candidate order, repeat on the slowest supported device, then repeat under sustained use. Record trial counts, thermal state and interruptions. Evaluate the same evidence, answer and fallback criteria for both variants.

On OS 27, read `response.usage.input.totalTokenCount`, `response.usage.input.cachedTokenCount` and `response.usage.output.totalTokenCount`. The cached count is part of the input total. Reasoning tokens are part of the output total. Keep `session.usage` for cumulative accounting. Summing successive cumulative snapshots overcounts earlier turns. Use Instruments to split requests that span multiple inferences. When counters are missing, mark the measurement unavailable and keep it outside calculations that require it.

## 4. Reproduce the arithmetic

From the repository root, run the offline [analyser](../scripts/measure.py) on [synthetic trials](../examples/trials.csv).

```sh
python3 skills/apple-foundation-models/scripts/measure.py skills/apple-foundation-models/examples/trials.csv
```

To use your data, copy the header into a new file. Use one row per single-inference trial. `variant` identifies the complete configuration, `device` a nonidentifying device class and `phase` one of `cold`, `warm` or `restored`. Keep OS and locale cohorts in separate files or encode them in the variant. Use `ok` for completed measurements and `failed`, `refused` or `cancelled` for the other outcomes. Preserve empty columns on incomplete rows.

Enter total input, cached input and output in tokens. Enter TTFT, generation duration and end-to-end time in milliseconds. Optional `expert` and `judge` are paired categorical labels for one [score dimension](judging.md). Keep source text, identifiers and model responses out of the CSV.

| Synthetic warm group | Computation | Interpretation |
| --- | --- | --- |
| 4 of 5 completed | 4 ok, 1 failed | Timing only the four completions hides one failure |
| 75% cached | 3,000 cached / 4,000 input | Weighted by input size |
| 50 tokens/s | 200 output / 4 seconds generating | Weighted by positive decode duration |
| 190 ms median TTFT | Middle pair of 180 and 200 ms | Model responsiveness |
| 1,285 ms median, 1,550 ms p95 | Sorted totals, nearest-rank p95 | Four completions make p95 the maximum |
| κ = 0.5 | Four pairs with three agreements | Arithmetic example only, too few for calibration |

A missing denominator yields `null`. The report covers completed requests for timing, reuse and judge metrics. Keep failure rates beside them. For an agentic sequence, record per-inference usage and separate request-level durations and outcomes. Repeating a request duration once per tool step biases the result.

## 5. Check memory, energy and quality

Run Allocations across repeated open → ask → cancel → close cycles. Compare peak and retained memory after the feature disappears. Look for retained sessions, captured view models, image buffers and indexes. On supported hardware, use Power Profiler over matched scenarios, including idle time and unused prewarms. Record thermal transitions. Reduce speculative work, batch sizes or image resolution when resources are constrained and verify text recognition again.

Choose the change only if it improves the user-visible bottleneck within your quality and energy budget. A higher cache fraction can accompany a slower result when the prompt is longer. Inspect p95, unsupported answers, truncation, cancellations and recovery with the same rigor as the median.

[Apple KV caching](https://developer.apple.com/documentation/foundationmodels/optimizing-key-value-caching-in-language-model-sessions) · [Token usage](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/usage-swift.struct) · [Profiling metrics](https://developer.apple.com/videos/play/wwdc2026/243/?time=727) · [Power Profiler](https://developer.apple.com/videos/play/wwdc2025/226/?time=112)
