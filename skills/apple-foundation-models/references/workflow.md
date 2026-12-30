# Build a Foundation Models feature in an existing app

Use this workflow for a new feature or a substantial change. A review starts at the first uncertain boundary. An isolated bug starts with reproduction. Use the app's existing architecture, testing conventions and deployment targets.

## 1. Define an observable result

Read the target's build settings, existing feature, model calls, signed capabilities, privacy commitments and tests. Find the actual point where generated output would enter the UI or persistence layer. If a deterministic query already solves the request, use it and reserve generation for the part that needs language understanding.

Capture a short contract in the working plan. The following is a filled example.

| Decision | Library reader |
| --- | --- |
| User outcome | Show the current rule answering a member's question and link to its passage |
| Supported targets | iOS and macOS 26+, with newer functionality behind capability checks |
| Allowed data | Current membership, branch and document revision. Pass at most three authorized passages to a fresh local session. |
| Prohibited effects | No messages, writes, other branches or remote inference |
| Recovery | Retain the question for a local keyword search or show the original policy |
| Evidence for acceptance | Verified source and span, no out-of-scope inputs, no stale UI and a measured answer rate |

Use project evidence for each cell. When a requirement is unclear, proceed with the narrowest useful local path and name the assumption. Resolve material ambiguity before sending data or adding effects.

## 2. Set the baseline and test cases

Read [platform](platform.md) and [localization](localization.md). Identify the target SDK separately from the minimum runtime. Decide how eligibility, locale and capability failures reach the view. Record the current non-AI behavior before changing it.

Start with three fixtures. A map loan lasts 14 days with a 3-day pickup window. A second policy omits a duration. A private branch reuses the public passage ID. Write the expected visible outcome, allowed source IDs, forbidden service calls and acceptable fallback for each. Keep a held-out family separate for [evaluation](evaluation.md).

## 3. Implement the thinnest complete path

Follow [ReaderWorkflow.swift](../examples/ReaderWorkflow.swift) with [Evidence.swift](../examples/Evidence.swift) and [Extract.swift](../examples/Extract.swift). Supply a trusted scope closure and an authorized index snapshot. The reader retrieves locally, generates an optional source ID and quote, validates provenance, rechecks access and returns the original passage for human review. The example deliberately has no write tool.

- **SwiftUI** — Keep the observable owner in the appropriate scene or feature. Use a task tied to document and account identity. Cancel it and invalidate the owner when access changes. Show `.review` as original source text, not a verified conclusion. Make the manual path accessible to VoiceOver.
- **UIKit or AppKit** — Hold the coordinator in the view controller or its view model. Cancel and invalidate on replacement. Apply view updates on the main actor. A Mac can have different documents open in two windows.
- **SwiftData or Core Data** — Build value snapshots on the store's executor. The sample assumes a prefiltered, bounded in-memory index. Move expensive work off the UI actor. Recheck membership and revision after asynchronous fetches and before inference.
- **App Intents or extensions** — Check target availability and execution constraints independently. Resolve membership in this process and use the same domain service. Return a safe result or continue in the foreground when interaction is required.

For related follow-ups, choose a lifetime from [sessions](sessions.md). For longer drafts, use [streaming](integration.md). For a runtime schema or controlled decoding, use [generation](generation.md). Add [retrieval](retrieval.md), [tools](tools.md) or [dynamic profiles](profiles.md) only when the feature needs them.

## 4. Exercise boundaries before expanding capabilities

Run the [threat walkthrough](security.md). Substitute a fake that produces malformed IDs, a cited but irrelevant sentence and a late error after a workspace switch. Assert what entered the model, which service methods ran and what ended up visible. Check account changes even when both workspaces contain the same record ID. If a write is requested, verify a fresh revision and an approval bound to the exact diff.

Treat routing as a product decision. For a permitted specialist or cloud route, use [orchestration](orchestration.md). Keep stricter local-only commitments on every failure path. Replace an unsupported dynamic workflow with explicitly sequenced Swift stages on older systems.

## 5. Evaluate, profile and iterate

Start with deterministic tests, then run the model on a supported device using synthetic or approved data. Test extraction accuracy and missing answers separately. Verify the tool path as well as the final answer. Calibrate any model judge before using it as a release criterion.

For a defect, trace one case using [Instruments](diagnostics.md). For cost, compare cold, warm and restored sessions using the [performance lab](performance.md). Change one factor and rerun the original failure and held-out suite. If the model cannot run locally, leave reproducible tests and label device quality and performance unmeasured.

## 6. Deliver the change

Report the changed target, behavior and supported routes. Give the commands or test schemes run, observed results, missing evidence and remaining risks. Distinguish a build check from a real model run. For a staged rollout, pick a small eligible cohort, compare fallback and correction rates against the baseline and keep the working manual path. Name the condition that disables the feature.

**Example handoff** — “The reader now returns an authorized source passage. The fake confirms that a late error from the previous workspace cannot replace it. The Mac target builds. The device quality benchmark still needs a compatible runtime, so rollout readiness remains unknown.”
