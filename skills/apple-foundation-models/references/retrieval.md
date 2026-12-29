# Retrieval, documents and specialized inputs

## Build a measurable retrieval pipeline

Foundation Models supplies generation and tool interfaces. The app owns document ingestion, indexing, ranking, access control and citations. Start with a lexical baseline such as [Evidence.swift](../examples/Evidence.swift) for exact terms. Add semantic retrieval when vocabulary mismatch is a measured problem.

1. Extract selectable text using PDFKit. When a page contains a scan, use Vision OCR and retain page and region information. Remove repeated headers, preserve tables with units and flag low-confidence text. Distinguish OCR failure from missing evidence.
2. Split on sections or paragraphs. Attach principal or ACL scope, document ID, revision, page, span, language and chunk ID. Limit overlap, then deduplicate at ranking time. Reindex edits and remove deleted or inaccessible passages and embeddings.
3. Apply authorization before ranking, including in the vector index. Recheck access before the prompt and again before displaying a citation. For a small corpus, compare lexical ranking with Natural Language embeddings where available or a compatible embedding model. Store encoder identity, dimensions and normalization policy. Rebuild when the representation changes.
4. Retrieve a bounded candidate set. For hybrid ranking, combine lexical and semantic ranks, for example by summing `1 / (60 + rank)` across lists. Tune the constant and k on development data. Measure recall before changing the answer prompt. Keep diverse sources within a token budget.
5. Supply only approved excerpts and stable opaque IDs. Use direct retrieval when evidence is mandatory, or register a narrow search tool for follow-up queries. Treat retrieved text as untrusted. Ask for cited spans, unknowns and conflicts.
6. Check returned IDs against the specific retrieval set, verify supporting spans and assess whether each claim follows. An exact substring match establishes provenance only. Return the source passage with navigation to the original page. Abstain on conflicting versions unless an authoritative precedence rule resolves them.

### Diagnose a wrong answer

Ask “How long may I keep a map?” with one current map policy, an obsolete policy, a separate branch's policy and a pickup deadline. If the current rule never reaches the prompt, inspect OCR, filtering and ranking. If the model picks the deadline despite the right passage, inspect extraction and distractors. If an unavailable source appears in the prompt, stop and repair scope enforcement first.

## Image, tagging or text?

- For text-heavy forms, OCR with page coordinates supports reproducible evidence checks. For a visual question on OS 27, check the model's `.vision` capability and use a `Prompt` containing an `Attachment` with a supported image and correct orientation. Keep only authorized images. Check metadata, cost and legibility. Verify critical numbers against the original.
- For broad labels, evaluate `SystemLanguageModel(useCase: .contentTagging)` and check that instance's availability. For a closed set, try a guided enum with an unknown case. For repeated high-volume classification, compare a dedicated classifier.
- A generative language model is not a generic vector encoder. Evaluate retrieval and generation separately. For sensitive data, include cached embeddings, snippets and thumbnails in the deletion policy.

[Multimodal prompting](https://developer.apple.com/documentation/foundationmodels/analyzing-images-with-multimodal-prompting) · [System model](https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel) · [Natural Language](https://developer.apple.com/documentation/naturallanguage/nlembedding)
