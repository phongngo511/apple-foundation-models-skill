# Apple Foundation Models Skill

A shared Swift engineering skill for **Codex** and **Claude Code**. Use it to build an on-device feature, trace a tool loop, check what crosses a model boundary or measure whether a prompt change actually helps.

[Start with the skill](skills/apple-foundation-models/SKILL.md) · [Browse the Apple API index](skills/apple-foundation-models/references/apple-index.md) · [Explore six Swift examples](skills/apple-foundation-models/examples) · [Try the practice cases](skills/apple-foundation-models/references/practice.md)

## Install

Choose one installation method per client. Both plugins load the same `apple-foundation-models` skill. The skill contains Markdown, reference links and Swift examples. It adds no runtime dependency to your app and runs no hooks.

### Codex

With a Codex CLI that supports plugin marketplaces, run in your terminal.

```sh
codex plugin marketplace add phongngo511/apple-foundation-models-skill
codex plugin add apple-foundation-models@phongngo511-skills
```

In a new session, type `$apple-foundation-models` or find the skill in `/skills`.

### Claude Code

Run these commands inside Claude Code.

```text
/plugin marketplace add phongngo511/apple-foundation-models-skill
/plugin install apple-foundation-models@phongngo511-skills
```

Open a new session and select the skill in the slash menu. The plugin-qualified name is `/apple-foundation-models:apple-foundation-models`.

<details>
<summary>Install the standalone skill or use a specific Git revision</summary>

Clone the repo and review the files. To pin a version, check out a reviewed commit before copying. Run the block for your client from the repository root. The commands below stop if a destination already exists.

```sh
git clone https://github.com/phongngo511/apple-foundation-models-skill.git
cd apple-foundation-models-skill
```

For Codex, use the personal skills directory.

```sh
dest="$HOME/.agents/skills/apple-foundation-models"
mkdir -p "$(dirname "$dest")" && mkdir "$dest" && cp -R skills/apple-foundation-models/. "$dest/"
```

For Claude Code, use the personal skills directory. Invoke it as `/apple-foundation-models`.

```sh
dest="$HOME/.claude/skills/apple-foundation-models"
mkdir -p "$(dirname "$dest")" && mkdir "$dest" && cp -R skills/apple-foundation-models/. "$dest/"
```

For a project-only install, put the complete skill directory under that project's `.agents/skills/` or `.claude/skills/`. A copied skill stays on that revision until you update the copy. Restart your client if discovery is stale.

[Codex skills](https://developers.openai.com/codex/skills/) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Claude marketplaces](https://code.claude.com/docs/en/plugin-marketplaces)
</details>

## Try it

> Review this SwiftUI feature for iOS 26 and 27. A cancelled stream sometimes replaces the next document's summary. Find the race and write a regression test.

> A required lookup keeps running after it returns a result. Trace the active profile, tool-calling mode and history. Show a bounded fix and its fallback for iOS 26.

> Build a local-only search over PDFs. Show which passage supports each answer and measure retrieval recall separately from unsupported claims.

## Follow one request

```mermaid
flowchart TD
    App["App checks scope, device and allowed routes"] --> S["Session assembles instructions and history"]
    S --> M["Selected model generates a response"]
    M -->|Tool call| T["Swift validates arguments and access"]
    T -->|Bounded evidence| S
    M -->|Draft| V["Check evidence and current revision"]
    V -->|Supported| R["Preview and confirm any changes"]
    V -->|Missing or conflicting| F["Ask for clarification or offer manual input"]
```

The guides distinguish iOS 26 baseline behavior, 26.4 token counting and iOS 27 additions. Check each member and device capability for the other Apple platforms. The skill directs the agent to load the guides relevant to each request.

| Engineering task | Guides |
| --- | --- |
| Understand the API and pick a deployment path | [Inference and availability](skills/apple-foundation-models/references/platform.md) · [Sessions, lifecycle and transcripts](skills/apple-foundation-models/references/sessions.md) |
| Produce useful Swift output | [Prompting, schemas and decoding](skills/apple-foundation-models/references/generation.md) · [Streaming, isolation and state](skills/apple-foundation-models/references/integration.md) |
| Coordinate multiple inference steps | [Tool calling](skills/apple-foundation-models/references/tools.md) · [Dynamic instructions and profiles](skills/apple-foundation-models/references/profiles.md) · [Context and token budgets](skills/apple-foundation-models/references/context.md) |
| Ground a feature in real data | [RAG, OCR, images and classification](skills/apple-foundation-models/references/retrieval.md) · [On-device, PCC, MLX, Core AI and orchestration](skills/apple-foundation-models/references/orchestration.md) |
| Prepare for production | [Privacy, security and recovery](skills/apple-foundation-models/references/reliability.md) · [Evaluation and probabilistic testing](skills/apple-foundation-models/references/evaluation.md) · [Instruments and edge performance](skills/apple-foundation-models/references/diagnostics.md) |

## Run the examples

The examples use a fictional library catalogue. Start with [Evidence.swift](skills/apple-foundation-models/examples/Evidence.swift) and [Extract.swift](skills/apple-foundation-models/examples/Extract.swift). Compare a returned citation with the current source revision. Then inspect [CatalogueTool.swift](skills/apple-foundation-models/examples/CatalogueTool.swift) and [Profiles.swift](skills/apple-foundation-models/examples/Profiles.swift) together to see the transition from lookup to synthesis.

| Command from the repository root | What it verifies |
| --- | --- |
| `python3 -m unittest discover -s tests -v` | Package structure, reference links and refresh behavior using Python 3.9+ |
| `sh scripts/check-swift.sh` | Swift 6 type checking against iOS 26 and 27 deployment targets using Xcode 27, plus local retrieval and tool checks on macOS 26+ |
| `sh scripts/smoke-model.sh` | Optional real on-device extraction and lookup on an eligible Mac running macOS 27 with Apple Intelligence enabled |

The smoke test uses synthetic data and no cloud provider. Model output can vary. For a scored run, add [LoanEvaluation.swift](skills/apple-foundation-models/examples/LoanEvaluation.swift) to an OS 27 Swift Testing target on a supported device. The sample demonstrates how to score a small dataset. Set product thresholds with a separate held-out benchmark.

## Refresh the Apple index

The initial index was assembled on **30 December 2026** from **48 Apple Developer pages** across [Foundation Models](https://developer.apple.com/documentation/foundationmodels) and [Evaluations](https://developer.apple.com/documentation/evaluations). The [source list](scripts/sources.txt) selects public Markdown pages. The [refresh script](scripts/refresh.py) extracts symbol names, platform availability and related documentation links. It does not mirror Apple's article text or execute downloaded code.

```sh
python3 scripts/refresh.py --check
python3 scripts/refresh.py
git diff -- skills/apple-foundation-models/references/apple-index.md
```

`--check` returns 0 for a match, 1 for a changed index and 2 on a fetch or format error. A failed refresh leaves the previous file in place. Review added or removed links, add new pages to the source list and check affected examples against the SDK. The index detects changes to linked APIs and metadata. Prose-only changes still need review. The guides are curated separately. Bump both plugin versions together when shipping a new version.

Independent community project. Inspired by [Eyadkelleh's Foundation Models skill](https://github.com/Eyadkelleh/apple_foundation_models_claude_skill). Apple, OpenAI and Anthropic do not maintain this repository.
