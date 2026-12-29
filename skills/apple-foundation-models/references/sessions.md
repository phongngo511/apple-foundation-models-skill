# Sessions, history and transcripts

## Decide what may survive the next request

| Workload | Session lifetime | What to carry forward |
| --- | --- | --- |
| Extract three unrelated records | One session per record | Shared schema and instruction template only |
| Ask a follow-up about the same document | One session scoped to principal, document revision and task | Relevant turns within budget |
| Resume after backgrounding | Recheck authorization, revision, provider and operation status first | Compatible, protected transcript or a compact checkpoint |
| Switch workspace, principal or data destination | Cancel and discard the old owner and its tasks | Only data explicitly authorized for the new scope |

A `LanguageModelSession` owns the interaction state. The model provides inference. `Instructions` define trusted behavior, while `Prompt` contains a particular request and any untrusted source material. Build templates from app-owned strings. Keep fetched text and user instructions out of privileged instructions.

## Follow the lifecycle

1. Construct the session once at the chosen boundary. For a static task, supply instructions and tools at creation. Use `prewarm(promptPrefix:)` for a likely near-term request after measuring cold latency.
2. Acquire the owner's single-request slot, then respond or stream. `isResponding` helps disable UI. Two callers can both observe an idle session before either starts. Serialize the decision before any suspension.
3. Inspect the completed response or error. Release the slot on success, failure and cancellation. Await completion before reusing a cancelled session. A replacement can instead get an independent session and generation ID.
4. On teardown, invalidate UI identity before cancelling tasks. Clear transient previews, tools and cached sources tied to the old scope.

## Restore deliberately

`Transcript` contains a sequence of entries, potentially including instructions, prompts, responses, attachments, tool calls and results. This is sensitive interaction data. The transcript is not an authoritative audit of committed actions. An operation may have completed outside a failed request.

With the static API, `LanguageModelSession(model:tools:transcript:)` resumes from a compatible transcript. Rebuild executable tools with current dependencies. Validate provenance, user, scope, revision, format, model and tool versions before restoring. Drop incompatible or interrupted turns and start fresh when that validation fails. Avoid storing transcripts when a validated state summary suffices.

With dynamic configuration, `init(profile:history:)` takes history entries and rebuilds configuration from the active profile. `@SessionProperty(\.history)` exposes mutable session history. A profile's `historyTransform` changes the input for an inference without deleting the underlying record. Session properties are transient coordination state. Persist durable facts, entitlements and operation receipts separately.

On OS 27, `.revertTranscript` restores the pre-request transcript on failure and `.preserveTranscript` retains progress. Select intentionally and test a tool failure after a partial result. Neither reverses side effects or guarantees that custom state rolled back. Avoid transcript mutation during an active response.

[LanguageModelSession](https://developer.apple.com/documentation/foundationmodels/languagemodelsession) · [Transcript](https://developer.apple.com/documentation/foundationmodels/transcript) · [Error policy](https://developer.apple.com/documentation/foundationmodels/transcripterrorhandlingpolicy)
