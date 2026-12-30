# Context budgeting and token optimization

Use the [cache and performance experiment](performance.md) to tell whether the new budget actually improves time to first token and end-to-end latency.

## Budget the whole interaction

For each inference estimate the cost of the active instructions, tool definitions, schema, selected history, current prompt and attachments. Reserve room for the next tool result, output, any reasoning overhead and a measured margin. Count an entry once. In particular, a transcript may already contain the current prompt and prior tool results.

`remaining for sources ≈ context size − fixed inputs − prior turns − output reserve − margin`

Illustrative budget only. A measured capacity of 8,000 with 1,100 fixed input tokens, 2,000 prior tokens, a 900 output allowance and 500 margin leaves 3,500 for sources and subsequent tool results. A 1,000-token tool allowance leaves 2,500 for retrieval. When the result is negative, change the plan before sending the prompt.

- Check `SystemLanguageModel.contextSize` at runtime with a suitable SDK. On OS 26.4+ use `try await model.tokenCount(for:)` for individual representations. Formatting overhead means the sum is an estimate. Character limits are coarse resource bounds. Compare English, Vietnamese and OCR noise directly.
- On OS 27 inspect `session.usage`, including input totals, cached tokens and output totals where available. Compare per-request traces with session-wide counters. Reused tokens may still occupy context. Never subtract cached tokens from window occupancy.
- Put stable instructions and schemas before changing content. Remove redundant tools and repeated copies of the same passage. Avoid rewriting the start of the transcript on every turn. A stable prefix can improve key-value cache reuse. Measure the result.
- Retain recent complete exchanges. Keep matching tool calls and outputs together, plus any IDs that a follow-up depends on. Blindly retaining the last N entries can orphan a result. For long work, maintain a Swift checkpoint containing verified facts, cited IDs, open questions and operation receipts. Exclude old directives and revalidate the checkpoint on restore.

## Recover from overflow

Recognize the older `LanguageModelSession.GenerationError.exceededContextWindowSize` and newer `LanguageModelError.contextSizeExceeded` paths where available. Preserve the user's input. Shrink the largest discretionary component, then try a fresh session with a compact checkpoint or fewer passages. Limit retries and reconcile prior effects first. A second attempt with identical context will generally fail again. Offer narrower search or a manual path when the request still cannot fit.

For long documents, split by section and page, extract per chunk, deduplicate overlapping quotes and merge deterministically. Escalate conflicting claims for review. Verify each final citation against the original source after compaction. Measure citation accuracy and omission rates along with token savings.

[Context window](https://developer.apple.com/documentation/foundationmodels/managing-the-context-window) · [Cache behavior](https://developer.apple.com/documentation/foundationmodels/optimizing-key-value-caching-in-language-model-sessions) · [Usage](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/usage-swift.struct)
