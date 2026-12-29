# Dynamic instructions, profiles and session properties

These APIs require the OS 27 generation of the framework. Keep a static session or explicit Swift state machine when supporting earlier runtimes.

## Pick one configuration layer

| Need | API | Decision |
| --- | --- | --- |
| Fixed behavior and capabilities | `LanguageModelSession(model:tools:instructions:)` | Create a new session when the task changes |
| Conditional instruction blocks or tools | `DynamicInstructions` | Compose `Instructions`, nested groups and tools in `body` |
| One concrete configuration | `LanguageModelSession.Profile` | Bind content to a model, options and lifecycle |
| A branch selected by state | `LanguageModelSession.DynamicProfile` | Resolve a single active profile for the next inference |
| A reusable transformation | `DynamicProfileModifier` and `.modifier` | Bundle repeated policy or instrumentation in a tested component |

A request may cause several evaluations of the dynamic body. Keep it cheap and free of side effects. Passing a value snapshot into a struct does not automatically track future changes to the original variable. Supply live state using supported mechanisms, or rebuild deliberately.

## Walk a bounded handoff

[Profiles.swift](../examples/Profiles.swift) uses [CatalogueTool.swift](../examples/CatalogueTool.swift). For a single validated book code, the first profile requires lookup. A tool output sets a session property. The next inference receives answer-only instructions with no further tools. An empty lookup ends in an explicit unknown. A throwing tool terminates the request. Reset by creating another session for a new independent code.

- Declare custom state in `SessionPropertyValues` with `@SessionPropertyEntry`. Read it from the active component through `@SessionProperty`. Track phase, count or a compact checkpoint. Recheck user privileges at the service.
- Use `onActivate` and `onDeactivate` for phase setup and teardown. `onPrompt` sees the newly added prompt. `onToolCall` observes an invocation, `onToolOutput` observes a returned result, and `onResponse` observes completion. Choose the event that actually establishes the transition. For writes, only a verified service receipt counts.
- For value settings, explicit generation options on the request take priority over inner settings, which take priority over outer defaults. Lifecycle handlers can accumulate. A nested pair of response observers can count the same response twice.
- Use `.model`, `.reasoningLevel`, `.maximumResponseTokens` and `.toolCallingMode` only where supported. A mode switch within one session can carry the earlier transcript across a provider boundary. Consult [routing](orchestration.md) before switching.
- Keep `historyTransform` pure. Access history through `@SessionProperty(\.history)` when a stateful change is required. History is read-only inside dynamic instructions and tools. Separate current context projection from data deletion.

A regression test should record ordered phase, allowed tools, model route, event kind and outcome. Change the phase on a missing result, add a conflicting call-site option and cancel mid-lookup. Assert termination, scope isolation and correct reset on the next task.

[Composition, precedence and callbacks](https://developer.apple.com/documentation/foundationmodels/composing-dynamic-sessions-with-instructions-and-profiles) · [DynamicProfile](https://developer.apple.com/documentation/foundationmodels/languagemodelsession/dynamicprofile)
