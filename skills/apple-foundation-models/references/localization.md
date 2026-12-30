# Localize the feature, the prompt and the evidence

A person's app language, the source language and the requested answer language can differ. Make those choices explicit. A supported device can still reject a particular locale or multilingual input.

## Decide before requesting a response

1. Obtain the current app locale. `Locale.current` takes app language into account. For an explicit output selection, use the user's supported choice. Keep the source locale as separate metadata when known.
2. Check the actual model instance with `supportsLocale(_:)`. Use `supportedLanguages` for discovery where available. For an unsupported task, preserve the source and offer manual search or an explicitly selected supported language. Recheck after a language change.
3. Build trusted instructions with the locale and output language. Apple documents the exact English prefix `The person's locale is \(locale.identifier).` for the system model outside US English. Evaluate that phrasing for your variant. Avoid inferring a language from a user's name or location.
4. Keep source quotes verbatim. Localize explanations separately. Keep programmatic keys and IDs stable across languages, then map enum cases to String Catalog entries in the UI. Never translate a tool name or record ID on the way to a repository.
5. Handle `unsupportedLanguageOrLocale` even after a successful preflight. Clear partial output on failure. Retest the fallback offline and after a mid-conversation language change.

## Use paired fixtures

| Source | Requested result | What to assert |
| --- | --- | --- |
| “Loan period 14 days. Pickup within 3 days.” | Vietnamese explanation, if supported | Loan duration is 14. Quoted evidence stays in English. |
| “Mượn trong 14 ngày. Nhận trong 3 ngày.” | English explanation, if supported | Preserve Vietnamese diacritics and source coordinates. |
| “Return by 03/04/27” with no region | A normalized date | Flag ambiguity. Ask for the source convention instead of guessing from the UI locale. |
| A fee printed as “1.234,50” | Currency amount | Parse using verified source conventions. Require a known currency and use Decimal for arithmetic. |
| An unsupported language or noisy mixed-script OCR | Any | No silent cloud request. Keep the source visible. |

Use Foundation formatting for dates, amounts, units and plural forms. Test right-to-left layout, long strings, Dynamic Type and voice output separately. If you normalize Unicode or repair OCR for search, preserve offset mappings to the original. A byte count is a resource limit, never a language-independent token estimate.

## Measure by language

Compare source retrieval recall, quoted-span validity, grounded answer rate, refusals and token usage by input/output language pair. Keep the same facts across translated variants and have a fluent reviewer inspect idioms and regional ambiguity. A global average can conceal a regression in one language. Test fallback branches using fakes even where the real model lacks support.

[Apple language and locale guidance](https://developer.apple.com/documentation/foundationmodels/supporting-languages-and-locales-with-foundation-models) · [Updating prompts](https://developer.apple.com/documentation/foundationmodels/updating-prompts-for-new-model-versions)
