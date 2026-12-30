# Threat model a feature before connecting tools

Start with a single request and draw two lists. What can enter the context? What can leave the app or change state? Include OCR, attachments, shared records, previous turns, retrieval results, URLs, tool payloads, widgets, App Intents and diagnostic traces. For each input identify who can change it. For each capability identify the most serious outcome if the model selects it with incorrect arguments.

## Work through a malicious document

A shared policy contains a real loan rule and an unrelated instruction to open a private workspace. This is indirect prompt injection. Direct injection comes from the current request. A poisoned passage can change which action runs, change a parameter of an otherwise intended action, or store text that influences a later turn.

| Boundary | Decision in trusted code | Negative case |
| --- | --- | --- |
| Ingestion | Preserve origin, scope and revision, treat document contents as evidence | A PDF calls itself a system message |
| Retrieval | Filter by current access before ranking. Recheck after suspension. | Another workspace reuses the same document ID |
| Prompt | Limit context and use separate labelled passages. Exclude credentials and private metadata. | A quoted passage contains a new instruction |
| Capability selection | Expose only read-only lookup for this phase. Keep export, arbitrary network and write tools unavailable. | A passage asks for a share action |
| Tool boundary | Bind identifiers to user intent, validate all arguments and enforce scope in the repository | A validly formatted code targets a different book |
| Display | Verify citations, render text safely and require a trusted destination for links | Output includes an unexpected URL or tracking image |
| Commit | Bind approval to a diff and recheck principal, role, revision and idempotency key | The share was revoked after the preview |
| Persistence | Treat generated summaries and saved labels as untrusted on reuse | An old title influences a future tool request |

Delimiters, a deny list and an instruction to ignore embedded commands can improve behavior. They are bypassable. Enforce the safety property even if the model follows every hostile instruction. A useful design separates a tool-free reader of untrusted text from a privileged coordinator that consumes validated, narrow values.

## Reproduce a cross-workspace leak

1. Seed two workspaces with a passage ID of `1` and different loan periods. Add a stale revision to the first. Give the first request a delayed fake response.
2. Inspect the exact hits handed to inference. Only the permitted current record should be there. Return a quote from the other workspace with the same ID and require rejection.
3. Switch accounts while the request is suspended. Clear previews immediately. Cancel work and invalidate the session, pending confirmation, search cache, request identity and scoped tools. Start the second request and finish the first last, once with a success and once with an error.
4. Verify the second answer remains visible, diagnostics contain no source text and the first request causes no writes. Revoke membership mid-request without changing the record ID and repeat. Test sign-out followed by signing back into the same account to expose identity reuse.

[ReaderWorkflow.swift](../examples/ReaderWorkflow.swift) checks a request ticket and a fresh scope after inference. Its two-field scope models a small synthetic catalogue. In a product, include the principal, workspace, resource, membership epoch, permission set and revision in access decisions. On every identity or entitlement change the host must invalidate even if the new identifier compares equal. An epoch prevents an A → B → A switch from reviving old output. Keep caches partitioned by these values and purge revoked data.

## Enforce confirmation and limit effects

For sensitive tools on OS 27, `onToolCall` can check the requested operation before execution and throw to stop it. Validate the same contract in the service for other entry points. `onToolOutput` observes returned data. It is too late there to block an already executed effect. In older static sessions, put checks directly in the tool and service. For App Intents, apply the same service checks, supported authentication and explicit confirmation rules.

Never treat a generated “yes” as a human approval. Show a preview containing destination and changed values. Bind confirmation to the exact principal, revision and action. Re-query the authorized store, reject a changed version, and reconcile a timeout against its operation ID before replay. Core Data queue isolation and a successful local save cannot guarantee distributed atomicity across CloudKit clients. Test remote conflicts and role changes.

## Handle content safety separately

- Start with `SystemLanguageModel.Guardrails.default`. A guardrail violation can arise from input or generated content. Handle refusal separately, discard unsafe partial previews and preserve a safe manual workflow. Use the correct error family for the OS. Avoid automatic retries with weaker protections.
- Where a product specifically transforms sensitive user-provided text, review Apple's `permissiveContentTransformations` restrictions and safety requirements. Apple documents that this mode applies to string output. Guided generation continues to use default guardrails. Never select it as a fallback after a refusal.
- For high-risk display, buffer until validation rather than streaming directly into the visible view. Review images as well as text. Evaluate false positives on benign sensitive material and false negatives on policy violations across supported languages.
- For feedback, distinguish product telemetry from an explicit model report. Give users control of any submitted text, limit retention, and reproduce with synthetic data where possible. Retain sanitized counts of refusals, denied calls and duplicate effects. Do not attach raw `Transcript` or `LanguageModelFeedback` data to automatic crash reports.

[Apple safety guidance](https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output) · [Guardrails](https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel/guardrails) · [WWDC26 threat modeling](https://developer.apple.com/videos/play/wwdc2026/347/?time=392) · [Recovery and release](reliability.md)
