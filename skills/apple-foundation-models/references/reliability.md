# Security, privacy and product reliability

Exercise the [injection, guardrail and cross-workspace tests](security.md) before adding tools or expanding what the feature can read.

## Trace the data before approving a feature

Inventory user input, image metadata, embeddings, history, tool arguments, tool outputs, model destinations, crash reports, feedback and backups. For each one, identify the permitted recipient, retention period and deletion path. An on-device model can still trigger a network tool or write to a synced store. Verify the entire feature against its privacy promise.

Treat prompts, retrieved content and generated arguments as untrusted. Keep secrets and privilege decisions outside prompts. Preserve the model's safety features. Gate actions using the current authenticated principal, authorized resource set and validation rules in trusted code. Bound input size and execution cost. Render generated Markdown as untrusted content and verify any external destination before opening it.

## Require evidence for a write

1. Derive a proposal from a typed draft and validated source IDs. Diff against the current record. Display effects, unresolved fields and the destination.
2. Where confirmation is required, bind approval to the exact change set, scope and record version. Re-fetch and verify the principal and revision at commit. Invalidate the preview if either changed.
3. Apply through the domain service using a durable operation ID and a transaction or server-side uniqueness guarantee. On timeout, look up the operation before retrying it. Record a receipt. A UI flag alone cannot protect against concurrent devices or process restarts.
4. Test double submit, app termination after commit, revoked access, malicious document content and cancellation while awaiting a tool. Assert the stored outcome as well as the UI.

## Classify a failure before retrying

| Signal | Recovery | Verify |
| --- | --- | --- |
| Model unavailable, unsupported locale or missing capability | Keep manual entry or deterministic search available | Existing user input survives |
| Context overflow | Reduce discretionary context and retry once if safe | No orphaned tool result or repeated effect |
| Safety violation or refusal | Stop, explain briefly and offer a safe alternative | No repeated attempts to bypass the decision |
| Invalid arguments, parsing or schema failure | Reject the draft or request a narrower supported output | Invalid values never become accepted facts |
| Tool denied or permission changed | Terminate the operation, invalidate scoped caches | Neither data nor source existence leaks |
| Concurrent session use or transcript mutation | Fix ownership, serialize and await completion | A second request cannot corrupt the first |
| Rate limit, network failure or PCC quota | Distinguish transient failures from exhausted quota. Respect retry hints and the operation deadline | Retries are bounded, cancellable and permitted |
| User cancellation or obsolete request | Suppress stale output, reconcile committed effects | No stale alert, duplicated action or silently retained preview |

Map OS 26 `LanguageModelSession.GenerationError` separately from OS 27 `LanguageModelError`, model-specific errors, `LanguageModelSession.Error` and parsing failures. Keep a fallback for new cases. Avoid matching localized descriptions or logging underlying errors verbatim.

For rollout, monitor redacted failure categories, completion and fallback rates, selected routes, timeouts and accepted corrections by app/OS version. Maintain a way to disable an unreliable path without removing the surrounding feature. Use synthetic transcripts for diagnostics. Never attach raw production sessions automatically.

[Apple safety guidance](https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output) · [Errors](https://developer.apple.com/documentation/foundationmodels/languagemodelerror) · [Feedback](https://developer.apple.com/documentation/foundationmodels/inspecting-session-transcripts-and-reporting-model-feedback)
