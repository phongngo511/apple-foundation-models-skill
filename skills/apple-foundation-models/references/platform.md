# Platform and inference

## Trace the feature

An app selects an allowed model and opens a session. The session assembles instructions, available tools, relevant history and a prompt. The model consumes tokens and predicts output under the active sampling and schema constraints. A tool request can cause further inference with new evidence. Swift validates the result before it reaches the UI or a domain operation.

Prompting, retrieval and tool results affect the input to inference. They do not train the model. Core ML runs model pipelines, such as classification or embeddings. App Intents exposes actions to the system. Either can participate in the same feature without becoming the conversation owner.

## Availability matrix

| Layer | Verify | Common mistake |
| --- | --- | --- |
| Build SDK | In the selected Xcode, inspect the generated interface for each initializer, member and overload. | Assuming `if #available` makes a missing symbol compile in an older SDK. |
| OS 26 family | On iOS, iPadOS, macOS and visionOS 26, start with `SystemLanguageModel`, static sessions, tools, streaming, guided generation and transcripts. | Using 27-only profiles in a path that must run on 26. |
| OS 26.4 | `SystemLanguageModel.tokenCount(for:)` gains overloads for prompts, instructions, tools, schemas and entries. Check the SDK's back-deployment annotations separately for `contextSize`. | Baking one window size into all versions and languages. |
| OS 27 family | Check dynamic sessions, generic `LanguageModel`, PCC, image input, usage and newer errors individually. Evaluations belongs in a test target. | Inferring every concrete model is available wherever the session type exists, especially on watchOS and tvOS. |
| Runtime | Gate the selected model, locale, required capabilities and app permissions. | Inferring eligibility from the OS, simulator or hardware name alone. |

With a recent SDK, availability annotations protect a low deployment target. If CI also uses an older SDK, isolate modern sources in an appropriately configured target or build condition and compile both paths. `canImport(FoundationModels)` by itself cannot distinguish framework generations.

## Resolve eligibility at the point of use

Switch on `SystemLanguageModel.default.availability`. Offer the existing manual path for `.deviceNotEligible`. For `.appleIntelligenceNotEnabled` explain the optional setting without blocking the surrounding task. For `.modelNotReady` preserve the input and allow a later retry. Include an unknown-case fallback. Recheck on return to the foreground or before a new request. Generation can still fail after a successful check.

Choose the language of the task explicitly. Check `supportsLocale(_:)`, use localized instructions and test mixed-language input, decimal separators and ambiguous dates. The user's UI language can differ from the source document. Avoid guessing a source language from the device region.

On supported versions inspect `variant` and `capabilities`. The system selects the installed on-device variant. Group regression results by model variant, OS build and locale, with an unknown group for new variants. Keep a working baseline while retesting prompts after a model change.

## Migrate older projects

The Xcode 27 SDK marks `SystemLanguageModel.Adapter` deprecated from 26.4 and obsoleted in 27 on iOS, macOS and visionOS. Audit adapter initializers and model assets before raising the deployment target. First replay the original task against the current default model. Compare a revised prompt, a grounded lookup or a separate specialized model on the same holdout. A custom [model provider](orchestration.md) owns its runtime and can have different data and distribution requirements.

Use [language and locale tests](localization.md) for a feature with multilingual inputs. Start a new capability check after changing models, even in the same session.

[Model availability](https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models) · [Languages](https://developer.apple.com/documentation/foundationmodels/supporting-languages-and-locales-with-foundation-models) · [Model updates](https://developer.apple.com/documentation/foundationmodels/updating-prompts-for-new-model-versions)
