# Hands-on practice

Use these cases for a guided explanation, interview practice or an implementation review. Fixtures are synthetic. Run model work only on an eligible destination.

| Exercise | Change or experiment | Observable result |
| --- | --- | --- |
| 1. Session ownership | Summarize one passage, immediately cancel, then select a second document | Only the latest result is visible. Disabling the model still permits manual use. |
| 2. Guided extraction | Add a pickup deadline next to a loan duration. Compare a plain answer and a typed draft. | Record shape errors separately from wrong facts and missing evidence. |
| 3. Read-only tool | Try BK123, malformed input, denial and duplicate calls | Observe which calls reach the service and which terminate early. |
| 4. Profile transition | Trace a lookup followed by synthesis. Remove the transition in a bounded test fixture. | The trace reveals repeated inference. The budget stops the loop. |
| 5. History budget | Add long passages and a tool call near the cut point | Project complete exchanges. Confirm the transcript remains intact after a pure transform. |
| 6. Retrieval | Mix current, stale and inaccessible passages | Only authorized current IDs reach the model. A mismatched citation is rejected. |
| 7. Model choice | Compare independent sessions with the same synthetic question. Inject an unavailable second route. | Record quality, usage and latency. The local-only policy never contacts a remote endpoint. |
| 8. Release decision | Introduce a new prompt and evaluate across locales and OCR noise | Share paired differences, retained inventions, fallback outcomes and a trace of the largest regression. |

For each case ask who owns the state, what evidence is sufficient, which failure stops the workflow, and how the user recovers.

## Revision checklist

- [ ] Explain one model request from trusted instructions to validated output. Identify who owns the session, what survives a turn and which paths can leave the device.
- [ ] Demonstrate unavailable hardware, an unsupported locale and an oversized prompt without losing user input.
- [ ] Show an empty lookup, an invalid argument and a duplicate call. Prove what the service actually did.
- [ ] Switch workspaces while awaiting a tool. Check the prompt, UI, persistent store, caches and telemetry.
- [ ] Present a held-out scorecard with denominators, disagreements, unscored rows and security failures.
- [ ] Compare a cold, warm and restored trace. Name the bottleneck, change one variable and verify the quality tradeoff.
- [ ] State what is verified on each target, what still requires hardware and how to disable a bad rollout.

Return to the [20-topic map](coverage.md) for any item that needs a worked example.
