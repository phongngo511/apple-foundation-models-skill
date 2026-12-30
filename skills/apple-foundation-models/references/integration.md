# Integrating with Swift apps

Follow [ReaderWorkflow.swift](../examples/ReaderWorkflow.swift) for a complete read-only path. The host owns the task and calls `invalidate()` on scope changes. The workflow owns the ticket, rechecks access and publishes an authorized passage or a fallback. See the [app workflow](workflow.md) for UIKit, SwiftUI, AppKit and extensions.

## Assign a single owner to each decision

| Boundary | Owns | Passes across |
| --- | --- | --- |
| SwiftUI or App Intent | Input, status, preview, confirmation, accessible fallback | User intent, immutable request ID |
| Coordinator | Scope, model route, deadline, cancellation and version checks | Bounded question, source IDs, drafts |
| Session adapter | Framework prompts, streams, tool registration and error mapping | Plain Swift values or domain failures |
| Repository | Authorization, fetch limits, validation, transactions, idempotency | Minimal authorized snapshots and receipts |

Make ordinary app code depend on the narrow operation it needs, such as `extract(question:sources:) async throws -> Draft`. Inject a deterministic fake for UI tests. Keep framework-generated partial types inside the adapter. Map into stable domain values before storing or sharing them.

## Streaming without stale updates

See [Stream.swift](../examples/Stream.swift). Keep one owner outside `View.body`, place UI state under `@MainActor` and adapt it to the project's observation system. Retain the task. Invalidate its generation on cancellation, scope changes and superseding requests. Check the generation again after every suspension that can publish results, including in error paths.

`streamResponse` yields snapshots. Replace the preview as the content grows. Appending each snapshot duplicates text. Let structured partial fields appear progressively and collect the completed response when a final typed value is required. Never commit a partially generated object. If output requires safety or evidence checks before display, buffer until they pass.

An actor isolates state but admits other work across `await`. Mark a shared session busy before suspension, clear it on every exit, and serialize or reject competing requests. Cancelling a task is cooperative. Do not infer that its tool stopped. Guard late results even after a cancel request.

## Persistence and background execution

Run Core Data work through the context's queue. Resolve IDs inside the correct context, produce immutable Sendable values and re-fetch the record at commit. Do not capture managed objects or a view in a tool. On a sync conflict, compare revisions and regenerate the preview. Store the user's accepted data independently of raw model output.

An App Intent can run with different UI, time and authorization constraints. Reconstruct its scope from authenticated app state and revalidate access. Use the existing app service for writes. When a confirmation UI or extra time is required, return a recoverable result and continue in the app. Do not assume an in-memory chat session exists.

Reproduce a race by starting a slow request for A, switching to B and completing A last. Assert that neither A's success nor A's error changes B's UI or storage.

[Response stream](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/responsestream) · [Session API](https://developer.apple.com/documentation/foundationmodels/languagemodelsession)
